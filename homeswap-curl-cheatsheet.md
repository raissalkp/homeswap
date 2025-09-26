# HomeSwap API — cURL Cheat Sheet

Set these first:
```bash
BASE_URL="https://api.homeswap.example.com/v1"
JWT="<paste-your-jwt>"
```

## Auth
**Sign up**
```bash
curl -X POST "$BASE_URL/auth/signup" -H "Content-Type: application/json" -d '{
  "name":"Ava Example",
  "email":"ava@example.com",
  "password":"hunter2example"
}'
```

**Login**
```bash
curl -X POST "$BASE_URL/auth/login" -H "Content-Type: application/json" -d '{
  "email":"ava@example.com",
  "password":"hunter2example"
}'
```

## Users
**Get me**
```bash
curl -H "Authorization: Bearer $JWT" "$BASE_URL/users/me"
```

**Update me**
```bash
curl -X PATCH "$BASE_URL/users/me" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "name":"Ava",
  "bio":"Love swapping homes!"
}'
```

**Start verification**
```bash
curl -X POST "$BASE_URL/users/me/verification/start" -H "Authorization: Bearer $JWT"
```

## Properties
**Create property**
```bash
curl -X POST "$BASE_URL/properties" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "title":"Sunny 2BR in Lisbon",
  "description":"Light-filled apartment near Alfama.",
  "city":"Lisbon",
  "country":"Portugal",
  "latitude":38.7223,
  "longitude":-9.1393,
  "capacity":4,
  "rules":"No smoking",
  "amenities":["wifi","kitchen","washer"]
}'
```

**List my properties**
```bash
curl -H "Authorization: Bearer $JWT" "$BASE_URL/properties?page=1&limit=20"
```

**Get signed photo URL**
```bash
curl -X POST "$BASE_URL/properties/<PROPERTY_ID>/photos/signed-url" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "filename":"livingroom.jpg",
  "content_type":"image/jpeg"
}'
```

**Add availability**
```bash
curl -X POST "$BASE_URL/properties/<PROPERTY_ID>/availability" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "start_date":"2025-07-01",
  "end_date":"2025-07-15",
  "min_nights":3,
  "max_nights":14
}'
```

## Desires & Matching
**Create desire**
```bash
curl -X POST "$BASE_URL/desires" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "desired_cities":["Dublin"],
  "start_date":"2025-08-01",
  "end_date":"2025-08-21",
  "flex_days":2,
  "radius_km":25
}'
```

**Search two-way matches**
```bash
curl -X POST "$BASE_URL/matches/search" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "origin_property_id":"<PROPERTY_ID>",
  "desired_cities":["Dublin"],
  "start_date":"2025-08-05",
  "end_date":"2025-08-18",
  "flex_days":3,
  "radius_km":25,
  "include_near_matches": true
}'
```

## Swaps & Messaging
**Create swap**
```bash
curl -X POST "$BASE_URL/swaps" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "property_a":"<YOUR_PROPERTY_ID>",
  "property_b":"<THEIR_PROPERTY_ID>",
  "start_date":"2025-08-10",
  "end_date":"2025-08-17"
}'
```

**Agree/cancel/complete swap**
```bash
curl -X PATCH "$BASE_URL/swaps/<SWAP_ID>" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{"status":"agreed"}'
```

**Send message**
```bash
curl -X POST "$BASE_URL/swaps/<SWAP_ID>/messages" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "message":"Hi! Excited to swap—what time is check-in?"
}'
```

## Payments
**Create deposit hold**
```bash
curl -X POST "$BASE_URL/payments/deposits" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "swap_id":"<SWAP_ID>",
  "amount":30000,
  "currency":"eur"
}'
```

**Release deposit**
```bash
curl -X POST "$BASE_URL/payments/<PAYMENT_ID>/release" -H "Authorization: Bearer $JWT"
```

## Reviews
**Create review**
```bash
curl -X POST "$BASE_URL/reviews" -H "Authorization: Bearer $JWT" -H "Content-Type: application/json" -d '{
  "swap_id":"<SWAP_ID>",
  "rating":5,
  "text":"Wonderful guest!",
  "reviewee_id":"<USER_ID>"
}'
```

## Public Search
```bash
curl "$BASE_URL/search/properties?city=Lisbon&capacity_min=2&amenities=wifi,kitchen"
```
