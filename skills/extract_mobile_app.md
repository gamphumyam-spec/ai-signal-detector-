# Extract Mobile App Evidence

Your task is to extract evidence related to Mobile Application presence.

Do NOT score High/Medium/Low.
Do NOT make assumptions.
Only return evidence explicitly found.

## Data Sources (priority)

1. Official Website (primary)
2. Google Search snippets
3. Facebook page

## Look for these signals

### App store links

- apps.apple.com
- App Store
- Download on the App Store
- play.google.com
- Google Play
- Get it on Google Play
- Huawei AppGallery

### App mentions

- Mobile app
- Our app
- Download our app
- Get the app
- Available on iOS
- Available on Android

### App-related pages

- /app
- /mobile-app
- /download-app

### App features

- App-exclusive deals
- Manage booking in app
- Mobile check-in
- Push notifications
- In-app booking

### Smart / AI app signals

- Personalized recommendations
- Smart itinerary
- AI assistant in app
- Smart notifications
- Recommended for you

## Evidence rules

Only include evidence that is explicitly visible.

GOOD examples:

- "App Store link found"
- "Google Play link found"
- "Download our app button found"
- "Mobile app mentioned"
- "App-exclusive deals mentioned"

BAD examples:

- "Probably has an app"
- "Large company likely has mobile app"

## Important notes

Do NOT count browser prompts like "Open in app" unless they clearly refer to the company’s own app.

Do NOT count third-party app links unless they are the company's official app.

Only count official mobile application evidence.

## Output format

Return JSON only.

Example:

{
  "mobile_app_evidence": [
    "App Store link found",
    "Google Play link found",
    "Download our app button found"
  ]
}