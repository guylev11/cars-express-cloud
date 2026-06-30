# CarsExpress Cloud — רשימת צילומי מסך להגשה

## חובה לצלם

| מס׳ | צילום מסך | איפה לצלם | סטטוס |
|---|---|---|---|
| 1 | האתר עובד ומציג רכבים | S3 Website URL | ☐ |
| 2 | יצירת הזמנה מוצלחת באתר | Frontend | ☐ |
| 3 | טבלת Vehicles עם שלושה רכבים | DynamoDB → Vehicles → Explore items | ☐ |
| 4 | טבלת Rentals עם הזמנות | DynamoDB → Rentals → Explore items | ☐ |
| 5 | שלוש פונקציות Lambda | Lambda → Functions | ☐ |
| 6 | הגדרת Handler באחת הפונקציות | Lambda → Runtime settings | ☐ |
| 7 | Environment variables באחת הפונקציות | Lambda → Configuration | ☐ |
| 8 | API Gateway Routes | API Gateway → CarsExpressAPI → Routes | ☐ |
| 9 | CORS configuration | API Gateway → CORS | ☐ |
| 10 | S3 Bucket עם קבצי frontend | S3 → Bucket → Objects | ☐ |
| 11 | Static website hosting | S3 → Bucket → Properties | ☐ |
| 12 | IAM Role הרשאות | IAM → CarsExpressLambdaRole | ☐ |
| 13 | CloudWatch logs | CloudWatch → Log groups → Lambda log | ☐ |
| 14 | GitHub repository | GitHub repo main page | ☐ |

## צילומי מסך מומלצים למצגת

- צילום אתר עם קטלוג רכבים.
- צילום API Gateway Routes.
- צילום DynamoDB Rentals אחרי יצירת הזמנה.
- צילום Lambda Functions.
- צילום ארכיטקטורה.

## שמות קבצים מומלצים

```text
01-frontend-catalog.png
02-frontend-rental-created.png
03-dynamodb-vehicles.png
04-dynamodb-rentals.png
05-lambda-functions.png
06-api-gateway-routes.png
07-s3-static-website.png
08-cloudwatch-logs.png
09-iam-role.png
10-github-repository.png
```
