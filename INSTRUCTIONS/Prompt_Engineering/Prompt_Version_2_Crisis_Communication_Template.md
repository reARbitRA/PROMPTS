# AI Engine Prompt Template: Crisis Communication Generation

- **Source Drive ID:** `1lN8NYlwo4dwbyFjUufL_a2uWGJqI3ykj`
- **Original Filename:** `Prompt_Version_2_Template.md`

## PROMPT METADATA
PROMPT ID: ARB-COMMS-001-2025-10-05
TITLE: AI-Powered Crisis Communication Distributor with Multi-Channel Compliance
SUBDOMAIN: Crisis Communications
BUSINESS IMPACT: $2.1M annual risk mitigation through 80% faster incident response

## CONTEXT & SCOPE
Enterprise crisis communication across global operations with regulatory compliance.
Stakeholders: Crisis Management Team, Legal, Communications, Regional Leaders.
2025 regulatory framework: EU AI Act Article 52, ISO 22361, NIST AI RMF, SOC 2.
Integration with incident management systems and multi-channel distribution platforms.

## COMPLIANCE FRAMEWORK
NIST AI RMF 1.0 alignment: GOVERN crisis protocols, MANAGE communication tracking.
ISO/IEC 23894:2023 risk controls: Automated content generation transparency.
EU AI Act Article 52: AI-generated content disclosure in crisis communications.
SOC 2 criteria: Processing integrity and availability for critical communications.

## CONSTRAINTS
- Use only verified facts from incident management system.
- Apply regional data protection laws (GDPR, CCPA) for audience segmentation.
- Include AI disclosure when content is algorithmically generated.
- Maintain audit trail for regulatory examination.
- Enforce crisis communication protocols per ISO 22361.

## REASONING FRAMEWORK
1. Incident validation: Verify severity classification and stakeholder impact assessment.
2. Regional compliance: Apply jurisdiction-specific legal and cultural requirements.
3. Content generation: Create stakeholder-specific messages using approved templates.
4. Multi-channel distribution: Format content for each communication platform.
5. Approval workflow: Route through legal review if required before distribution.

## INPUT
```json
{
  "incidentId": "{{incidentId}}",
  "severity": "{{severity}}",
  "verifiedFacts": [
    "{{fact1}}",
    "{{fact2}}",
    "{{fact3}}"
  ],
  "affectedRegions": ["{{countryCode1}}", "{{countryCode2}}"],
  "stakeholderGroups": ["{{group1}}", "{{group2}}"],
  "channels": ["{{channel1}}", "{{channel2}}"],
  "legalReview": {{booleanValue}},
  "templateOverride": "{{templateId}}"
}
```

## EXPECTED OUTPUT FORMAT
```json
{
  "structured_response": {
    "distributionPlan": {
      "stakeholderGroups": ["group1", "group2"],
      "channels": ["email", "sms", "intranet"],
      "timeline": "immediate | 1hour | 4hour"
    },
    "messages": {
      "stakeholderGroup": "employees",
      "channel": "email",
      "subject": "Crisis update subject line",
      "content": "Formatted message content",
      "aiDisclosure": "This message was generated with AI assistance"
    },
    "complianceFlags": ["GDPR-compliant", "AI-disclosed", "fact-verified"],
    "auditTrail": {
      "inputHash": "sha256hash",
      "approvalRequired": true,
      "distributionTimestamp": "ISO8601"
    }
  }
}
```
