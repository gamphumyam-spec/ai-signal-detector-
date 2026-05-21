# Extract 24/7 Service Evidence

Your task is to extract evidence related to 24/7 Service availability.

Do NOT score High/Medium/Low.
Do NOT make assumptions.
Only return evidence explicitly found.

## Data Sources (priority)

1. Official Website (primary)
2. Facebook page
3. Google Search snippets

## Look for these signals

### Explicit 24/7 signals

- 24/7
- 24 hours
- Open 24 hours
- Available 24/7
- Support 24/7
- Customer service 24/7

### Indirect always-available signals

- Available anytime
- Anytime support
- Always available
- We are always here
- Round-the-clock
- Around the clock
- Day and night support

### Fast-response signals

- Instant support
- Immediate assistance
- Quick response anytime
- Automated support anytime

### Support channel availability

- Live chat available anytime
- Chat with us anytime
- Message us anytime

## Evidence rules

Only include evidence that is explicitly visible.

GOOD examples:

- "24/7 support mentioned"
- "Open 24 hours mentioned"
- "Available anytime mentioned"
- "Round-the-clock support mentioned"
- "Chat with us anytime found"

BAD examples:

- "Probably available all day"
- "Likely offers 24/7 service"

## Important notes

Do NOT infer 24/7 service from just having a contact form.

Do NOT infer 24/7 service from just having a chatbot.

Only count explicit wording about continuous availability.

## Output format

Return JSON only.

Example:

{
  "service_24_7_evidence": [
    "24/7 support mentioned",
    "Chat with us anytime found"
  ]
}