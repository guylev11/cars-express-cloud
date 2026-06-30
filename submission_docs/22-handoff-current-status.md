# CarsExpress Cloud — מצב נוכחי והמשך עבודה

## כתובות פעילות

S3 Website URL:

```text
http://carsexpress-frontend-718897322117.s3-website-us-east-1.amazonaws.com
```

API Gateway Base URL:

```text
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com
```

Region:

```text
us-east-1
```

## מה כבר עובד

הזרימה הטכנית עובדת מקצה לקצה:

```text
S3 Static Website → API Gateway → Lambda → DynamoDB
```

נבדק בפועל:

| רכיב | סטטוס |
|---|---|
| טעינת רכבים באתר | עובד |
| GET /vehicles | עובד |
| GET /dashboard | עובד |
| POST /rentals | עובד, החזיר HTTP 201 |
| יצירת הזמנה מהממשק | עובד |
| שמירת הזמנה ב־DynamoDB Rentals | עובד |
| CORS | עובד |
| S3 Static Website | עובד |

## משאבי AWS שנוצרו

| שירות | שם / פרטים |
|---|---|
| S3 Bucket | carsexpress-frontend-718897322117 |
| API Gateway | CarsExpressAPI |
| API ID | xbr3z7bj44 |
| DynamoDB Table | Vehicles |
| DynamoDB Table | Rentals |
| Lambda | CarsExpressGetVehicles |
| Lambda | CarsExpressCreateRental |
| Lambda | CarsExpressGetDashboardStats |
| IAM Role | CarsExpressLambdaRole |

## מה נשאר לעשות

1. לאסוף צילומי מסך סופיים מ־AWS Console.
2. לעדכן את מסמך ההגשה עם צילומי המסך.
3. להכין/לעדכן מצגת 8–12 שקפים.
4. להעלות את הקוד ל־GitHub או CodeCommit.
5. לצלם או לתרגל Live Demo.
6. להוסיף README סופי ל־Repository.
7. להחליט אם מוסיפים שירות בחירה נוסף כגון Cognito או SES, אם המרצה דורש שני שירותי בחירה מעבר לשירותי החובה.

## גישה למי שממשיך

מי שממשיך את העבודה צריך גישה ל־AWS Console ב־Region `us-east-1`.
אין צורך לתת סיסמת root. יש ליצור IAM User או להשתמש ב־IAM Identity Center.

הרשאות נדרשות להמשך:

- AmazonS3FullAccess
- AWSLambda_FullAccess
- AmazonDynamoDBFullAccess
- AmazonAPIGatewayAdministrator
- CloudWatchLogsFullAccess
- IAMReadOnlyAccess

רק אם צריך לשנות Roles/Policies, יש לתת לאדם אחד בלבד הרשאת IAM חזקה יותר, למשל IAMFullAccess, ובזהירות.

## בדיקות מהירות למי שממשיך

1. לפתוח את אתר S3 ולראות רכבים.
2. לפתוח `/vehicles` בדפדפן ולראות JSON של רכבים.
3. לפתוח `/dashboard` בדפדפן ולראות נתוני דשבורד.
4. ליצור הזמנה באתר עם תאריכים חדשים.
5. לבדוק שההזמנה מופיעה ב־DynamoDB → Rentals.

