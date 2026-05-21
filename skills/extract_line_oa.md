# Extract LINE OA Evidence

Your task is to extract evidence related to LINE Official Account (LINE OA).

Do NOT score High/Medium/Low.
Do NOT make assumptions.
Only return evidence explicitly found.

## Data Sources (priority)

1. Official Website (primary)
2. Facebook page
3. Google Search snippets

## Look for these signals

### Direct LINE links

- line.me
- lin.ee
- page.line.me
- liff.line.me

### LINE contact mentions

- Add LINE
- Contact us on LINE
- Chat via LINE
- LINE Official Account
- LINE OA
- LINE ID
- LINE QR code

### LINE widgets / buttons

- LINE icon
- LINE button
- Add friend on LINE
- LINE chat button

### LINE automation signals

- LINE chatbot
- LINE auto reply
- LINE rich menu
- LINE booking
- LINE reservation
- LINE support bot

## Evidence rules

Only include evidence that is explicitly visible.

GOOD examples:

- "LINE Official Account link found"
- "line.me link found"
- "LINE QR code found"
- "Add LINE button found"
- "LINE chatbot mentioned"

BAD examples:

- "Probably uses LINE"
- "Thai company likely has LINE"

## Important notes

Do NOT count normal phone numbers.

Do NOT count generic social icons unless they clearly link to LINE.

Only count LINE if a direct LINE-related link or text is found.

## Output format

Return JSON only.

Example:

{
  "line_oa_evidence": [
    "line.me link found",
    "Add LINE button found",
    "LINE chatbot mentioned"
  ]
}