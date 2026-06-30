# חוזה API

## GET /vehicles
מחזיר רשימת רכבים.

### Response 200
```json
[
  {
    "vehicleId": "car-001",
    "manufacturer": "Suzuki",
    "model": "Swift",
    "category": "Family",
    "branch": "Tel Aviv",
    "pricePerDay": 180,
    "imageKey": "vehicles/suzuki-swift.jpg",
    "status": "active"
  }
]
```

## POST /rentals
יוצר הזמנה חדשה.

### Request
```json
{
  "vehicleId": "car-001",
  "customerName": "Boaz",
  "customerEmail": "boaz@example.com",
  "startDate": "2026-07-01",
  "endDate": "2026-07-04"
}
```

### Response 201
```json
{
  "rentalId": "rent-123",
  "status": "confirmed",
  "message": "Rental created successfully"
}
```

### Response 400
```json
{
  "error": "Invalid rental dates"
}
```

### Response 409
```json
{
  "error": "Vehicle is not available for the selected dates"
}
```

## GET /dashboard
מחזיר נתוני דשבורד בסיסיים.

### Response 200
```json
{
  "totalVehicles": 5,
  "activeRentals": 2,
  "rentalsByCategory": {
    "Family": 1,
    "SUV": 1
  }
}
```
