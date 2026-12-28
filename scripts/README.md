# Google Drive Deep Prompt Scanner

Paginates through **100% of your Google Drive** (no 100-file limit) and extracts instruction prompts from:
- Markdown / plain text (`.md`, `.txt`)
- Google Docs (exported as plain text)
- Google AI Studio prompts (`application/vnd.google-makersuite.prompt` JSON — extracts `systemInstruction` + first user prompt)

## Setup
```bash
pip install google-api-python-client google-auth-oauthlib
```

Place your Google OAuth desktop client file at `credentials.json` (in the repo root or pass `--credentials /path/to/credentials.json`).

## Run
```bash
python scripts/scan_drive_prompts.py --credentials credentials.json --out INSTRUCTIONS
```

Outputs:
- Categorized `.md` files under `INSTRUCTIONS/Engineering/`, `Book_Generation/`, `Prompt_Engineering/`, `Creative_And_Music/`, `Roleplay_And_Personas/`, `NSFW/`, and `Uncategorized/`.
- `INSTRUCTIONS/NSFW/README.md` with an 18+ legal-age notice.
- `INSTRUCTIONS/INDEX.csv` and `INSTRUCTIONS/INDEX.md`.
