# AI Potential Usage Signal Detector

Your task is to analyze a company and determine AI potential usage signals.

You must follow this workflow exactly.

Do NOT skip steps.
Do NOT score before collecting evidence.
Do NOT make assumptions.

---

## Step 1: Gather evidence

Run these extractor skills:

1. skills/extract_customer_support.md
2. skills/extract_24_7_service.md
3. skills/extract_booking_system.md
4. skills/extract_line_oa.md
5. skills/extract_social_media.md
6. skills/extract_mobile_app.md

Collect all evidence from each extractor.

---

## Step 2: Score signals

Use:

references/scoring_rules.md

Convert evidence into final signal levels.

Allowed levels:

- High
- High-Medium
- Medium
- Low

---

## Step 3: Return final result

Return JSON only.

Format:

{
  "Customer Support": "",
  "24/7 Service": "",
  "Booking System": "",
  "LINE OA": "",
  "Facebook / Instagram": "",
  "Mobile Application": ""
}

---

## Important Rules

Use only:

- Official Website (primary)
- Facebook
- Google Search

Only count explicit evidence.

Do NOT guess.

Do NOT infer missing features.

If evidence is unclear, choose the lower confidence level.