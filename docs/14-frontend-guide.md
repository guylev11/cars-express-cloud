# שלב 4 — Frontend ודמו

נוסף ממשק Web סטטי בסיסי שאפשר להריץ מקומית או להעלות ל-S3 Static Website.

## קבצים

| קובץ | תפקיד |
|---|---|
| `frontend/index.html` | מבנה המסכים |
| `frontend/styles.css` | עיצוב בסיסי |
| `frontend/app.js` | לוגיקה וחיבור ל-API |
| `frontend/config.js` | הגדרת כתובת API Gateway |
| `frontend/demo-data/vehicles.json` | נתוני דמו מקומיים |

## מסכים קיימים

1. קטלוג רכבים.
2. סינון רכבים.
3. טופס הזמנה.
4. דשבורד מנהל בסיסי.

## הרצה מקומית

מתוך תיקיית הפרויקט:

```bash
python -m http.server 8080 -d frontend
```

ואז לפתוח בדפדפן:

```text
http://localhost:8080
```

כאשר `config.js` לא מכיל כתובת API, הממשק עובד במצב Demo מקומי.

## חיבור ל-API Gateway

לאחר ששלב 3 עובד, פותחים את:

```text
frontend/config.js
```

ומעדכנים:

```javascript
window.CARS_EXPRESS_API_BASE_URL = "https://YOUR_API_ID.execute-api.REGION.amazonaws.com/STAGE";
```

לדוגמה:

```javascript
window.CARS_EXPRESS_API_BASE_URL = "https://abc123.execute-api.eu-west-1.amazonaws.com/prod";
```

## העלאה ל-S3

לאחר החיבור ל-API:

1. יוצרים bucket ב-S3.
2. מעלים את כל הקבצים מתוך `frontend/`.
3. מפעילים Static Website Hosting.
4. מוודאים ש-`index.html` מוגדר כ-index document.
5. מצלמים מסך של bucket ושל האתר עובד.

## בדיקות לפני הצגה

- [ ] קטלוג נטען.
- [ ] סינון עובד.
- [ ] כפתור בחירת רכב מעביר את מזהה הרכב לטופס.
- [ ] יצירת הזמנה מחזירה הודעת הצלחה.
- [ ] דשבורד נטען.
- [ ] לאחר חיבור AWS — הזמנה מופיעה בטבלת Rentals.
