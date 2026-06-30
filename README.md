# CarsExpress Cloud

מערכת ענן לניהול והשכרת רכבים, המבוססת על האפיון הקיים של CarsExpress ומותאמת לדרישות פרויקט הגמר בקורס ניהול מערכות ענן (AWS).

## מטרת הפרויקט
להדגים פתרון עסקי בענן AWS עבור חברת השכרת רכבים: קטלוג רכבים, חיפוש, יצירת הזמנה, שמירת נתונים, דשבורד ניהולי וניטור פעולות.

## שירותי AWS מתוכננים

| סוג | שירות | תפקיד במערכת |
|---|---|---|
| חובה | DynamoDB | בסיס נתונים לרכבים והזמנות |
| חובה | Amazon S3 | אחסון תמונות רכבים ו/או Frontend סטטי |
| חובה | AWS Lambda | לוגיקה עסקית: רכבים, הזמנות, דשבורד |
| חובה | API Gateway | חשיפת API לממשק המשתמש |
| חובה | IAM | הרשאות בין Lambda, DynamoDB, S3 ו-CloudWatch |
| בחירה | **SES** | שליחת מייל אישור הזמנה ללקוח |
| בחירה | **CloudWatch Dashboard** | ניטור ויזואלי: Lambda, API, DynamoDB, SES |

## מבנה התיקיות

```text
cars-express-cloud/
├── docs/
├── database/
├── lambdas/
├── frontend/
└── validation/
```

## סטטוס עבודה

- שלב 1: בסיס פרויקט, דרישות, ארכיטקטורה וחוזי API — הושלם.
- שלב 2: מימוש קוד Lambda ונתוני דוגמה — השלב הבא.
- שלב 3: חיבור AWS בפועל — לאחר שלב 2.
- שלב 4: Frontend ו-Demo — לאחר API עובד.
- שלב 5: מסמך הגשה, מצגת וצילומי מסך.

## שלב 2 — Backend מקומי

נוסף קוד Lambda תואם AWS עבור:

- `GET /vehicles`
- `POST /rentals`
- `GET /dashboard`

בדיקת תקינות:

```bash
python validation/validate_stage2.py
```

הקוד רץ במצב מקומי מול קובצי JSON, ובהמשך ירוץ ב-AWS מול DynamoDB באמצעות משתני סביבה.

## Frontend סטטי

קיים ממשק Web בסיסי בתיקיית `frontend/`.

הרצה מקומית:

```bash
python -m http.server 8080 -d frontend
```

בדיקת תקינות Frontend:

```bash
python validation/validate_frontend.py
```

## שירותי AWS פעילים – סטטוס מלא

| שירות | משאב | כתובת / שם |
|-------|------|------------|
| DynamoDB | Vehicles, Rentals | us-east-1 |
| Lambda | CarsExpressGetVehicles | us-east-1 |
| Lambda | CarsExpressCreateRental | us-east-1 |
| Lambda | CarsExpressGetDashboardStats | us-east-1 |
| API Gateway | CarsExpressAPI | https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com |
| S3 | carsexpress-frontend-* | http://carsexpress-frontend-718897322117.s3-website-us-east-1.amazonaws.com |
| IAM | CarsExpressLambdaRole | כולל הרשאות DynamoDB, CloudWatch, SES |
| **SES** | **Verified sender** | **שליחת מייל אישור לאחר הזמנה** |
| **CloudWatch** | **Dashboard: CarsExpress** | **ניטור ויזואלי של כל השירותים** |

## צילומי מסך נדרשים להגשה

יש לצרף Screenshots של (תיקייה: `screenshots/`):
- [ ] DynamoDB – טבלאות Vehicles + Rentals
- [ ] Lambda – רשימת Functions + Configuration של כל אחת
- [ ] API Gateway – Stages + Routes
- [ ] IAM – Role + Attached Policies
- [ ] S3 – Bucket + Static Website Configuration
- [ ] **SES – Verified Identities**
- [ ] **CloudWatch – Dashboard CarsExpress**

## הפעלת שירותי הבחירה ב-AWS

ראה מדריך מלא: [`docs/24-ses-cloudwatch-guide.md`](docs/24-ses-cloudwatch-guide.md)

```bash
# יצירת Dashboard ב-CloudWatch
aws cloudwatch put-dashboard \
  --dashboard-name CarsExpress \
  --dashboard-body file://infra/cloudwatch-dashboard.json \
  --region us-east-1

# עדכון IAM Policy עם הרשאת SES
aws iam put-role-policy \
  --role-name CarsExpressLambdaRole \
  --policy-name CarsExpressInlinePolicy \
  --policy-document file://infra/lambda-dynamodb-cloudwatch-policy.json
```
