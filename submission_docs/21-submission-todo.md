# CarsExpress Cloud — משימות אחרונות לפני הגשה

## דברים שכבר עובדים

- [x] DynamoDB Vehicles
- [x] DynamoDB Rentals
- [x] Lambda getVehicles
- [x] Lambda createRental
- [x] Lambda getDashboardStats
- [x] API Gateway Routes
- [x] POST /rentals עובד
- [x] GET /vehicles עובד
- [x] GET /dashboard עובד
- [x] S3 Static Website
- [x] Frontend מחובר ל־API
- [x] הזמנה מהממשק נשמרת ב־DynamoDB

## דברים שנשאר לעשות

- [ ] להעתיק את S3 Website URL למסמך.
- [ ] לצלם את כל צילומי המסך מהרשימה.
- [ ] להעלות את הפרויקט ל־GitHub.
- [ ] לעדכן README עם כתובת האתר ו־API URL.
- [ ] להכין מסמך Word סופי להגשה.
- [ ] להכין מצגת 8–12 שקפים.
- [ ] לתרגל דמו חי.
- [ ] להכין גיבוי בדמות צילומי מסך או סרטון קצר.

## GitHub — מבנה מומלץ

```text
cars-express-cloud/
├── frontend/
├── lambdas/
├── database/
├── aws/
├── infra/
├── docs/
├── README.md
└── dist/
```

## מה להדגיש בהצגה

1. המערכת התחילה מאפיון קודם של מערכת השכרת רכבים.
2. בוצעה התאמה לארכיטקטורת AWS.
3. נבנה מימוש עובד בענן.
4. קיימת זרימה מלאה מקצה לקצה.
5. נעשה שימוש בשירותי חובה ובשירותי בחירה.
6. יש בדיקות ודמו חי.

## גרסת דמו מומלצת

לפני ההצגה, ליצור מראש הזמנה אחת עם תאריכים שונים כדי לוודא שהכול עובד.

תאריכי דמו מומלצים:

```text
2027-01-10 עד 2027-01-12
```

אם מתקבלת שגיאת 409, לבחור תאריכים אחרים.


## כתובות סופיות

כתובת האתר הסופית:

```text
http://carsexpress-frontend-718897322117.s3-website-us-east-1.amazonaws.com
```

כתובת ה־API:

```text
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com
```
