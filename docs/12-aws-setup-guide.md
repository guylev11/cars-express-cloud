# שלב 3 — מדריך הקמה ב-AWS

המטרה בשלב 3 היא להעביר את הקוד שנבדק מקומית אל AWS, בלי לשנות את הלוגיקה העסקית.

## סדר עבודה מומלץ

1. יצירת טבלאות DynamoDB.
2. טעינת נתוני seed לטבלאות.
3. יצירת IAM Role עבור Lambda.
4. יצירת שלוש פונקציות Lambda.
5. העלאת אותה חבילת zip לכל הפונקציות.
6. הגדרת משתני סביבה.
7. בדיקה דרך Test Events.
8. חיבור API Gateway.
9. בדיקת API חיצונית.
10. צילום מסכים להגשה.

---

## 1. יצירת DynamoDB

צרו שתי טבלאות:

### Vehicles

| הגדרה | ערך |
|---|---|
| Table name | `Vehicles` |
| Partition key | `vehicleId` |
| Type | String |

### Rentals

| הגדרה | ערך |
|---|---|
| Table name | `Rentals` |
| Partition key | `rentalId` |
| Type | String |

אפשר להשתמש ב-On-demand capacity כדי להימנע מהגדרות מיותרות.

---

## 2. טעינת נתוני Seed

לאחר הרצת:

```bash
python scripts/generate_dynamodb_seed.py
```

ייווצרו הקבצים:

- `aws/seed-vehicles-dynamodb.json`
- `aws/seed-rentals-dynamodb.json`

טעינה באמצעות AWS CLI:

```bash
aws dynamodb batch-write-item --request-items file://aws/seed-vehicles-dynamodb.json
aws dynamodb batch-write-item --request-items file://aws/seed-rentals-dynamodb.json
```

מי שלא משתמש ב-AWS CLI יכול להכניס את הנתונים ידנית מהקבצים `database/*.seed.json`.

---

## 3. יצירת Lambda Role

צרו IAM Role עבור Lambda עם הרשאות:

- DynamoDB read/write לטבלאות Vehicles ו-Rentals.
- CloudWatch Logs.

לשם ההגשה אפשר להשתמש במדיניות המצורפת בקובץ:

`infra/lambda-dynamodb-cloudwatch-policy.json`

---

## 4. הכנת קובץ ZIP ל-Lambda

הריצו:

```bash
python scripts/package_lambdas.py
```

ייווצר הקובץ:

```text
dist/cars-express-lambdas.zip
```

מעלים את אותו zip לכל שלוש פונקציות Lambda.

---

## 5. יצירת פונקציות Lambda

| Lambda name | Handler |
|---|---|
| CarsExpressGetVehicles | `lambdas.getVehicles.app.handler` |
| CarsExpressCreateRental | `lambdas.createRental.app.handler` |
| CarsExpressGetDashboardStats | `lambdas.getDashboardStats.app.handler` |

Runtime: Python 3.12 או Python 3.11.

---

## 6. משתני סביבה לכל Lambda

| משתנה | ערך |
|---|---|
| RUN_MODE | `aws` |
| VEHICLES_TABLE | `Vehicles` |
| RENTALS_TABLE | `Rentals` |

---

## 7. בדיקת Lambda לפני API Gateway

בתוך כל Lambda השתמשו בקובצי הבדיקה מתוך:

```text
aws/test-events/
```

בדיקות חשובות:

- `getVehicles.json` אמור להחזיר רשימת רכבים.
- `createRental-valid.json` אמור ליצור הזמנה.
- `createRental-overlap.json` אמור להחזיר שגיאת 409.
- `getDashboardStats.json` אמור להחזיר סיכום.

---

## 8. חיבור API Gateway

צרו REST API או HTTP API עם הנתיבים הבאים:

| Method | Path | Lambda |
|---|---|---|
| GET | `/vehicles` | CarsExpressGetVehicles |
| POST | `/rentals` | CarsExpressCreateRental |
| GET | `/dashboard` | CarsExpressGetDashboardStats |

חשוב להפעיל CORS כדי שה-Frontend יוכל לקרוא ל-API.

---

## 9. בדיקות API

לאחר Deploy ל-Stage, בדקו:

```bash
curl https://YOUR_API_URL/vehicles
```

יצירת הזמנה:

```bash
curl -X POST https://YOUR_API_URL/rentals \
  -H "Content-Type: application/json" \
  -d '{"vehicleId":"car-002","customerName":"Demo User","customerEmail":"demo@example.com","startDate":"2026-07-10","endDate":"2026-07-12"}'
```

---

## 10. צילום מסכים להגשה

חובה לצלם:

- DynamoDB: טבלאות Vehicles/Rentals.
- Lambda: שלוש הפונקציות.
- Lambda: משתני סביבה של פונקציה אחת.
- API Gateway: routes.
- IAM: Role של Lambda.
- CloudWatch: logs לאחר קריאה ל-Lambda.
- תוצאה של API עובד.
