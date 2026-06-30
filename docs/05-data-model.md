# מודל נתונים — DynamoDB

## טבלה: Vehicles

| שדה | סוג | דוגמה | הערה |
|---|---|---|---|
| vehicleId | string | car-001 | Partition key |
| manufacturer | string | Suzuki | יצרן |
| model | string | Swift | דגם |
| category | string | Family | קטגוריה |
| branch | string | Tel Aviv | סניף |
| pricePerDay | number | 180 | מחיר ליום |
| imageKey | string | vehicles/suzuki-swift.jpg | קובץ ב-S3 |
| status | string | active | סטטוס |

## טבלה: Rentals

| שדה | סוג | דוגמה | הערה |
|---|---|---|---|
| rentalId | string | rent-001 | Partition key |
| vehicleId | string | car-001 | מזהה רכב |
| customerName | string | Boaz | שם לקוח |
| customerEmail | string | boaz@example.com | מייל |
| startDate | string | 2026-07-01 | תאריך התחלה |
| endDate | string | 2026-07-04 | תאריך סיום |
| status | string | confirmed | סטטוס הזמנה |
| createdAt | string | ISO timestamp | זמן יצירה |

## החלטה תכנונית
נבחר DynamoDB כי הוא Serverless, מהיר להקמה ומתאים לדמו. עבור מערכת אמת עם שאילתות מורכבות אפשר לשקול RDS/Aurora, אך לפרויקט זה DynamoDB מקצר עבודה ומספק מענה מלא לדרישה של בסיס נתונים.
