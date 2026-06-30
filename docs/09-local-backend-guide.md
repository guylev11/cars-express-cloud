# שלב 2 — מדריך Backend מקומי

מטרת השלב היא לוודא שהלוגיקה העסקית עובדת לפני שמעלים את הקוד ל-AWS Lambda.

## מה נבנה בשלב זה

| פונקציה | Endpoint עתידי | תפקיד |
|---|---|---|
| getVehicles | GET /vehicles | החזרת קטלוג רכבים, כולל סינון בסיסי |
| createRental | POST /rentals | יצירת הזמנה, בדיקת שדות, בדיקת תאריכים ומניעת חפיפה |
| getDashboardStats | GET /dashboard | נתוני דשבורד בסיסיים למנהל |

## איך מריצים בדיקות מקומיות

מתוך תיקיית הפרויקט:

```bash
python validation/validate_stage2.py
```

או ישירות:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## מה נבדק

1. `getVehicles` מחזירה את רכבי הדמו.
2. `getVehicles` תומכת בסינון לפי קטגוריה.
3. `createRental` חוסמת שדות חסרים.
4. `createRental` חוסמת תאריכים לא תקינים.
5. `createRental` חוסמת הזמנה חופפת לאותו רכב.
6. `createRental` יוצרת הזמנה תקינה.
7. `getDashboardStats` מחזירה סיכום נתונים.

## דוגמאות אירועים מקומיים

### GET /vehicles

```python
from lambdas.getVehicles.app import handler

response = handler({"queryStringParameters": None}, None)
print(response)
```

### GET /vehicles?category=SUV

```python
from lambdas.getVehicles.app import handler

response = handler({"queryStringParameters": {"category": "SUV"}}, None)
print(response)
```

### POST /rentals

```python
import json
from lambdas.createRental.app import handler

response = handler({
    "body": json.dumps({
        "vehicleId": "car-002",
        "customerName": "Demo User",
        "customerEmail": "demo@example.com",
        "startDate": "2026-07-10",
        "endDate": "2026-07-12"
    })
}, None)
print(response)
```

## החלטות תכנוניות

- בשלב המקומי הנתונים נשמרים בקובצי JSON תחת `database/`.
- ב-AWS אותו קוד יעבוד מול DynamoDB כאשר נגדיר `RUN_MODE=aws`.
- המימוש שומר על חוזה API זהה בין הסביבה המקומית לבין AWS.
