# Extract Customer Support Evidence

Your task is to extract evidence related to Customer Support.

Do NOT score High/Medium/Low.
Do NOT make assumptions.
Only return evidence explicitly found.

## Data Sources (priority)

1. Official Website (primary)
2. Facebook page
3. Google Search snippets

## Look for these signals

### Basic support

- Contact us
- Contact page
- Support page
- Customer support
- Help center
- FAQ
- Help desk

### Communication channels

- Email address
- Phone number
- WhatsApp
- Messenger
- LINE support

### Live support tools

- Live chat
- Chat with us
- Chat now
- Support widget

### Support platforms

- Zendesk
- Intercom
- Freshdesk
- HubSpot chat
- Tawk.to

### AI / automation signals

- Chatbot
- AI assistant
- Virtual assistant
- Automated support
- Auto reply

## Evidence rules

Only include evidence that is explicitly visible.

GOOD examples:

- "FAQ page found"
- "Live chat widget found"
- "Zendesk support detected"
- "Messenger support link found"

BAD examples:

- "Probably has support"
- "May use chatbot"

## Output format

Return JSON only.

Example:

{
  "customer_support_evidence": [
    "FAQ page found",
    "Live chat widget found",
    "Messenger support link found"
  ]
}