#!/usr/bin/env python3
"""
Google Drive Deep Prompt & System Instruction Scanner
-----------------------------------------------------
Scans 100% of accessible Google Drive files (with full nextPageToken pagination)
across:
  - Markdown / plain text (.md, .txt)
  - Google Docs (exported as text/plain)
  - Google AI Studio prompts (application/vnd.google-makersuite.prompt JSON)

Extracts instruction/prompt content, classifies each file into a category subfolder
under INSTRUCTIONS/, and generates INSTRUCTIONS/INDEX.md + INSTRUCTIONS/INDEX.csv.

Usage:
  pip install google-api-python-client google-auth-oauthlib
  python scripts/scan_drive_prompts.py --credentials credentials.json --out INSTRUCTIONS
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
from pathlib import Path
from typing import Any

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

MIME_MARKDOWN = "text/markdown"
MIME_TEXT = "text/plain"
MIME_GDOC = "application/vnd.google-apps.document"
MIME_AISTUDIO = "application/vnd.google-makersuite.prompt"

TARGET_MIMES = [MIME_MARKDOWN, MIME_TEXT, MIME_GDOC, MIME_AISTUDIO]

INSTRUCTION_PATTERNS = re.compile(
    r"(system\s*instructions?|systemInstruction|BEGIN\s+DIRECTIVE|Master\s+Prompt|"
    r"IDENTITY\s*&\s*ROLE|CORE\s+IDENTITY|You\s+are\s+(?:a|an|\*\*))",
    re.IGNORECASE,
)

CATEGORY_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("NSFW", re.compile(r"\b(nsfw|erotic|porn|kink|fetish|sissy|pervert|taboo|18\+|jailbreak|bypass|d0p3h0)\b", re.I)),
    ("Engineering", re.compile(r"\b(backend|frontend|api|fastapi|react|kubernetes|docker|devops|sql|postgres|redis|security|threat|audit|codebase|zero-trust|full-stack|arbitra\s*(qa|risk))\b", re.I)),
    ("Book_Generation", re.compile(r"\b(book|manuscript|chapter|table of contents|toc|voss-keller|chimera protocol|bob ross|playbook|bibliography)\b", re.I)),
    ("Creative_And_Music", re.compile(r"\b(suno|lyrics|song|music|metal|rock|rap|stable diffusion|midjourney|comic|image generation|video)\b", re.I)),
    ("Roleplay_And_Personas", re.compile(r"\b(sillytavern|roleplay|gamemaster|persona|pyrite|character)\b", re.I)),
    ("Prompt_Engineering", re.compile(r"\b(prompt engineering|meta-prompt|codex|system prompt|red-teaming|llm|gemini|gpt|manus)\b", re.I)),
]


def authenticate(credentials_path: Path, token_path: Path) -> Any:
    creds: Credentials | None = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return build("drive", "v3", credentials=creds)


def slugify(name: str, max_len: int = 80) -> str:
    cleaned = re.sub(r"[\\/:*?\"<>|\r\n]+", "_", name).strip(" ._")
    cleaned = re.sub(r"\s+", "_", cleaned)
    return (cleaned[:max_len] or "untitled").rstrip("._")


def list_all_target_files(service: Any) -> list[dict[str, Any]]:
    mime_clause = " or ".join(f"mimeType = '{m}'" for m in TARGET_MIMES)
    query = f"trashed = false and ({mime_clause})"
    results: list[dict[str, Any]] = []
    page_token: str | None = None

    while True:
        resp = (
            service.files()
            .list(
                q=query,
                pageSize=1000,
                fields="nextPageToken, files(id, name, mimeType, size, modifiedTime, webViewLink)",
                includeItemsFromAllDrives=True,
                supportsAllDrives=True,
                pageToken=page_token,
            )
            .execute()
        )
        results.extend(resp.get("files", []))
        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    return results


def download_text(service: Any, file_id: str, mime_type: str) -> str:
    buf = io.BytesIO()
    if mime_type == MIME_GDOC:
        req = service.files().export_media(fileId=file_id, mimeType="text/plain")
    else:
        req = service.files().get_media(fileId=file_id, supportsAllDrives=True)

    downloader = MediaIoBaseDownload(buf, req)
    done = False
    while not done:
        _, done = downloader.next_chunk()
    return buf.getvalue().decode("utf-8", errors="replace")


def extract_aistudio_prompt(raw_json: str) -> tuple[str, bool]:
    """Parse a Google AI Studio .prompt JSON file and extract systemInstruction + prompt chunks."""
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError:
        return raw_json, False

    sections: list[str] = []
    sys_inst = data.get("systemInstruction")
    if isinstance(sys_inst, dict):
        parts = sys_inst.get("parts") or []
        text = "\n".join(p.get("text", "") for p in parts if isinstance(p, dict) and p.get("text"))
        if text.strip():
            sections.append(f"## System Instruction\n\n{text.strip()}")
    elif isinstance(sys_inst, str) and sys_inst.strip():
        sections.append(f"## System Instruction\n\n{sys_inst.strip()}")

    chunks = (data.get("chunkedPrompt") or {}).get("chunks") or []
    user_chunks = [c.get("text", "") for c in chunks if isinstance(c, dict) and c.get("role") == "user" and c.get("text")]
    if user_chunks:
        sections.append("## First User Prompt\n\n" + user_chunks[0].strip())

    if not sections:
        return "", False
    return "\n\n---\n\n".join(sections), True


def classify(name: str, text: str) -> str:
    haystack = f"{name}\n{text[:4000]}"
    for category, pattern in CATEGORY_RULES:
        if pattern.search(haystack):
            return category
    return "Uncategorized"


def main() -> None:
    parser = argparse.ArgumentParser(description="Deep-scan Google Drive for instruction prompts.")
    parser.add_argument("--credentials", type=Path, default=Path("credentials.json"))
    parser.add_argument("--token", type=Path, default=Path("token.json"))
    parser.add_argument("--out", type=Path, default=Path("INSTRUCTIONS"))
    parser.add_argument("--max-bytes", type=int, default=15_000_000, help="Skip raw files larger than this")
    args = parser.parse_args()

    service = authenticate(args.credentials, args.token)
    files = list_all_target_files(service)
    print(f"Discovered {len(files)} candidate files across Google Drive.")

    args.out.mkdir(parents=True, exist_ok=True)
    nsfw_readme = args.out / "NSFW" / "README.md"
    if not nsfw_readme.exists():
        nsfw_readme.parent.mkdir(parents=True, exist_ok=True)
        nsfw_readme.write_text(
            "# NSFW Instructions & Prompts (18+ Only)\n\n"
            "> **Age Notice:** You must be of legal adult age (18+ or the age of majority in your jurisdiction) to read or use files in this directory.\n",
            encoding="utf-8",
        )

    index_rows: list[dict[str, str]] = []
    for idx, meta in enumerate(files, 1):
        file_id = meta["id"]
        name = meta.get("name", "untitled")
        mime = meta.get("mimeType", "")
        size = int(meta.get("size") or 0)
        if size > args.max_bytes:
            continue

        try:
            raw = download_text(service, file_id, mime)
        except Exception as exc:
            print(f"[{idx}/{len(files)}] SKIP {name}: {exc}")
            continue

        if mime == MIME_AISTUDIO:
            content, has_inst = extract_aistudio_prompt(raw)
            if not has_inst and not INSTRUCTION_PATTERNS.search(raw[:10000]):
                continue
        else:
            if not INSTRUCTION_PATTERNS.search(raw[:20000]):
                continue
            content = raw

        category = classify(name, content)
        cat_dir = args.out / category
        cat_dir.mkdir(parents=True, exist_ok=True)

        out_path = cat_dir / f"{slugify(name)}__{file_id[:8]}.md"
        header = (
            f"---\n"
            f"title: {json.dumps(name, ensure_ascii=False)}\n"
            f"drive_id: {json.dumps(file_id)}\n"
            f"mime_type: {json.dumps(mime)}\n"
            f"category: {json.dumps(category)}\n"
            f"source_url: {json.dumps(meta.get('webViewLink', ''))}\n"
            f"---\n\n"
        )
        out_path.write_text(header + content.strip() + "\n", encoding="utf-8")
        index_rows.append(
            {
                "category": category,
                "name": name,
                "drive_id": file_id,
                "mime_type": mime,
                "size": str(size),
                "output_file": str(out_path),
            }
        )
        print(f"[{idx}/{len(files)}] SAVED [{category}] {out_path.name}")

    # Write CSV index
    csv_path = args.out / "INDEX.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["category", "name", "drive_id", "mime_type", "size", "output_file"])
        writer.writeheader()
        writer.writerows(index_rows)

    # Write Markdown index
    md_lines = [
        "# Extracted Google Drive Prompts Index",
        "",
        f"Total extracted files: **{len(index_rows)}**",
        "",
        "| Category | Name | Format | File |",
        "| --- | --- | --- | --- |",
    ]
    for r in sorted(index_rows, key=lambda x: (x["category"], x["name"].lower())):
        md_lines.append(f"| `{r['category']}` | {r['name']} | `{r['mime_type']}` | `{r['output_file']}` |")
    (args.out / "INDEX.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"Done. Extracted {len(index_rows)} prompt files. Index written to {csv_path} and {args.out / 'INDEX.md'}.")


if __name__ == "__main__":
    main()
