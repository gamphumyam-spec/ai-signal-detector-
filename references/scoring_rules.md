# AI Potential Signal Scoring Rules

Your task is to convert extracted evidence into signal levels.

Use ONLY the evidence provided by extractor skills.

Do NOT search for new information.
Do NOT make assumptions.
Do NOT infer missing evidence.

Return final signal levels only.

Allowed levels:

- High
- High-Medium
- Medium
- Low

---

## 1. Customer Support

Evidence source:

customer_support_evidence

Rules:

High:
- chatbot found
- live chat found
- help center found
- FAQ + live support combination
- Zendesk / Intercom / Freshdesk detected

Medium:
- contact page only
- email support
- phone support
- WhatsApp / Messenger support only

Low:
- no evidence

---

## 2. 24/7 Service

Evidence source:

service_24_7_evidence

Rules:

High:
- "24/7" explicitly mentioned
- "Open 24 hours"
- "Support 24/7"

Medium:
- "available anytime"
- "always available"
- "round-the-clock"

Low:
- no evidence

Important:
Do NOT infer 24/7 from chatbot alone.

---

## 3. Booking System

Evidence source:

booking_system_evidence

Rules:

High:
- booking engine found
- availability calendar found
- payment option found
- instant confirmation found
- booking platform detected (FareHarbor, Rezdy, Bokun, etc.)

Medium:
- reservation form only
- "Book now" button only
- "Check availability" only

Low:
- no evidence

---

## 4. LINE OA

Evidence source:

line_oa_evidence

Rules:

High:
- line.me link found
- LINE Official Account link found
- Add LINE button found
- LINE QR code found
- LINE chatbot found

Medium:
- LINE mentioned only
- LINE ID mentioned only

Low:
- no evidence

---

## 5. Facebook / Instagram

Evidence source:

social_media_evidence

Rules:

High:
- Facebook link found
- Instagram link found
- Messenger contact button found
- recent activity visible

High-Medium:
- Facebook link found
- Instagram link found
- but no activity evidence

Medium:
- only one social profile found

Low:
- no evidence

Important:
Ignore social share buttons.

---

## 6. Mobile Application

Evidence source:

mobile_app_evidence

Rules:

High:
- App Store link found
- Google Play link found
- Download app button found

Medium:
- app mentioned only
- app page found without store link

Low:
- no evidence

---

## Final Output Format

Return JSON only.

Example:

{
  "Customer Support": "High",
  "24/7 Service": "High",
  "Booking System": "High",
  "LINE OA": "High",
  "Facebook / Instagram": "High-Medium",
  "Mobile Application": "High"
}