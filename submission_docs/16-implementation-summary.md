# CarsExpress Cloud — סיכום מימוש AWS

## מצב הפרויקט

המערכת הועברה מאפיון מערכת Figma/ERP לפרויקט ענן פעיל על גבי AWS.

הזרימה שעובדת בפועל:

```text
S3 Static Website → API Gateway → AWS Lambda → DynamoDB
```

## רכיבי AWS שמומשו

| רכיב | שירות AWS | סטטוס | תפקיד במערכת |
|---|---|---|---|
| Frontend | Amazon S3 Static Website | עובד | אירוח ממשק המשתמש |
| API | Amazon API Gateway HTTP API | עובד | חשיפת endpoints למערכת |
| Business Logic | AWS Lambda | עובד | לוגיקה עסקית: רכבים, הזמנות, דשבורד |
| Database | Amazon DynamoDB | עובד | שמירת רכבים והזמנות |
| Permissions | IAM | עובד | הרשאות Lambda ל־DynamoDB ול־CloudWatch |
| Monitoring | CloudWatch Logs | עובד | לוגים של הרצת Lambda |
| Optional Auth Layer | Amazon Cognito | מתוכנן / אופציונלי | ניתן להציג כשלב הרחבה לניהול משתמשים |

## API Gateway

Base URL:

```text
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com
```

| Method | Path | Lambda | סטטוס |
|---|---|---|---|
| GET | `/vehicles` | CarsExpressGetVehicles | עובד |
| POST | `/rentals` | CarsExpressCreateRental | עובד |
| GET | `/dashboard` | CarsExpressGetDashboardStats | עובד |

## DynamoDB Tables

| Table | Partition key | שימוש |
|---|---|---|
| Vehicles | vehicleId | קטלוג רכבים |
| Rentals | rentalId | הזמנות רכבים |

## Lambda Functions

| Function | Handler | תפקיד |
|---|---|---|
| CarsExpressGetVehicles | `lambdas.getVehicles.app.handler` | החזרת קטלוג רכבים וסינון בסיסי |
| CarsExpressCreateRental | `lambdas.createRental.app.handler` | יצירת הזמנה, ולידציה וחסימת חפיפה |
| CarsExpressGetDashboardStats | `lambdas.getDashboardStats.app.handler` | נתוני דשבורד ניהולי |

## בדיקות שעברו

| בדיקה | תוצאה |
|---|---|
| קריאת קטלוג רכבים דרך URL | עבר |
| קריאת דשבורד דרך URL | עבר |
| יצירת הזמנה דרך CloudShell/curl | עבר — HTTP 201 |
| חסימת הזמנה חופפת | עבר — HTTP 409 |
| הצגת רכבים ב־Frontend | עבר |
| יצירת הזמנה מהממשק | עבר |
| שמירת הזמנה ב־DynamoDB | עבר |

## פרטי אתר S3

יש להשלים את כתובת האתר לאחר צילום מסך מסביבת AWS:

```text
S3 Website URL: http://carsexpress-frontend-718897322117.s3-website-us-east-1.amazonaws.com
```
