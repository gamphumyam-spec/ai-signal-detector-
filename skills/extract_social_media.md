# Extract Social Media Evidence

Your task is to extract evidence related to Facebook and Instagram presence.

Do NOT score High/Medium/Low.
Do NOT make assumptions.
Only return evidence explicitly found.

## Data Sources (priority)

1. Official Website (primary)
2. Facebook page
3. Google Search snippets

## Look for these signals

### Social profile links

- facebook.com
- fb.com
- m.facebook.com
- instagram.com
- ig.me

### Social buttons / icons

- Facebook icon
- Instagram icon
- Follow us on Facebook
- Follow us on Instagram

### Engagement / contact signals

- Message us
- Send message
- Chat on Messenger
- DM us
- Contact via Instagram
- WhatsApp button on Facebook

### Commerce / booking signals

- Book now
- Shop now
- Reserve via DM
- Order via message

### Activity signals

- Recent posts visible
- Reviews visible
- Ratings visible
- Follower count visible

### Automation signals

- Auto reply
- Usually replies instantly
- Response time shown
- Messenger bot
- Instagram auto-reply

## Evidence rules

Only include evidence that is explicitly visible.

GOOD examples:

- "Facebook link found"
- "Instagram link found"
- "Messenger contact button found"
- "Book now button on Facebook found"
- "Recent Facebook posts visible"
- "Messenger bot mentioned"

BAD examples:

- "Probably has Facebook"
- "Seems active on Instagram"

## Important notes

Do NOT count embedded social posts unless they clearly link to the official profile.

Do NOT count social share buttons (e.g. "Share on Facebook").

Only count official company social profiles.

## Output format

Return JSON only.

Example:

{
  "social_media_evidence": [
    "Facebook link found",
    "Instagram link found",
    "Messenger contact button found",
    "Recent Facebook posts visible"
  ]
}