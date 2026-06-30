# Lambda Functions

תיקייה זו מכילה קוד Lambda תואם AWS עבור CarsExpress Cloud.

## פונקציות

| תיקייה | תפקיד |
|---|---|
| getVehicles | מחזירה קטלוג רכבים |
| createRental | יוצרת הזמנה חדשה ומבצעת וולידציה |
| getDashboardStats | מחזירה נתוני דשבורד |
| shared | קוד משותף: HTTP responses, repository, validation, business logic |

## הרצה מקומית

```bash
python validation/validate_stage2.py
```

## התאמה ל-AWS

כאשר `RUN_MODE=aws`, הקוד משתמש ב-DynamoDB דרך boto3.
כאשר `RUN_MODE=local`, הקוד משתמש בקובצי JSON מקומיים.
