# CarsExpress Cloud — Stage 6 Figma-style Frontend

ממשק מעוצב מחדש עבור CarsExpress Cloud.

הגרסה הזו משתמשת באותו API שכבר עובד:

```text
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com
```

## מה השתנה

- Header מקצועי יותר עם Brand וניווט.
- Hero section עם איור רכב וקריאה לפעולה.
- חיפוש מהיר לרכב לפי קטגוריה / סניף / מחיר.
- כרטיסיות רכבים מעוצבות יותר.
- טופס הזמנה נקי וברור יותר.
- דשבורד מנהל משופר.
- שמירה על אותם IDs בקוד כדי שהחיבור ל-API ימשיך לעבוד.

## העלאה ל-S3 דרך CloudShell

לאחר העלאת קובץ ה-ZIP ל-CloudShell וחילוץ שלו, יש להריץ:

```bash
REGION="us-east-1"
BUCKET="carsexpress-frontend-718897322117"
FRONTEND_DIR=$(dirname "$(find . -path '*frontend/index.html' | head -n 1)")
aws s3 sync "$FRONTEND_DIR" "s3://$BUCKET" --delete
```

לאחר מכן לפתוח:

```text
http://carsexpress-frontend-718897322117.s3-website-us-east-1.amazonaws.com
```

אם הדפדפן מציג גרסה ישנה, לבצע Ctrl+F5.
