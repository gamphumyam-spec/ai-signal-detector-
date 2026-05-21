# Extract Booking System Evidence

Your task is to extract evidence related to Booking System.

Do NOT score High/Medium/Low.
Do NOT make assumptions.
Only return evidence explicitly found.

## Data Sources (priority)

1. Official Website (primary)
2. Facebook page
3. Google Search snippets

## Look for these signals

### Booking actions

- Book now
- Reserve now
- Book online
- Reservation
- Make a booking
- Start booking
- Book your trip
- Check availability

### Booking engine features

- Availability calendar
- Date picker
- Guest selector
- Time slot selector
- Availability checker
- Instant confirmation
- Real-time availability

### Checkout / payment

- Checkout
- Payment
- Pay now
- Credit card
- Online payment
- Secure payment
- Stripe
- PayPal

### Booking platforms / widgets

- FareHarbor
- Rezdy
- Bokun
- TrekkSoft
- Checkfront
- Peek Pro
- Regiondo

### AI / automation signals

- Smart recommendations
- Recommended packages
- Personalized suggestions
- Dynamic pricing
- AI itinerary
- Auto upsell

## Evidence rules

Only include evidence that is explicitly visible.

GOOD examples:

- "Book now button found"
- "Availability calendar found"
- "Instant confirmation mentioned"
- "FareHarbor booking widget detected"
- "Online payment option found"

BAD examples:

- "Probably has booking"
- "Looks like a booking system"

## Output format

Return JSON only.

Example:

{
  "booking_system_evidence": [
    "Book now button found",
    "Availability calendar found",
    "Online payment option found"
  ]
}