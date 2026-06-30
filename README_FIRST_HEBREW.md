# CarsExpress Cloud — חבילה סופית מאוחדת

זו החבילה המאוחדת שצריך לשמור ולהעביר למי שממשיך את הפרויקט.

## מה יש בחבילה

- `frontend/` — גרסת הממשק האחרונה והמעוצבת יותר, מחוברת ל־API Gateway.
- `lambdas/` — קוד פונקציות Lambda.
- `dist/cars-express-lambdas.zip` — קובץ ZIP מוכן להעלאה ל־AWS Lambda.
- `database/` — נתוני seed מקומיים.
- `aws/` — קבצי seed ואירועי בדיקה ל־AWS.
- `infra/` — Policy בסיסית להרשאות Lambda מול DynamoDB/CloudWatch.
- `docs/` — מסמכי אפיון, Use Cases, ארכיטקטורה, API, מודל נתונים והנחיות טכניות.
- `submission_docs/` — מסמכי הגשה ודמו: סיכום מימוש, תסריט דמו, בדיקות, פרומפטים, משימות שנותרו ומצב נוכחי.
- `handoff/` — מסמך מסירה Word למי שממשיך את העבודה.
- `original_uploaded_files/` — הקבצים המקוריים שהועלו: אפיון ישן, קובץ Figma והנחיות הפרויקט החדש.

## כתובות פעילות בפרויקט

S3 Website:
http://carsexpress-frontend-718897322117.s3-website-us-east-1.amazonaws.com

API Gateway:
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com

Region:
us-east-1

## משאבי AWS שהוקמו

DynamoDB tables:
- Vehicles
- Rentals

Lambda functions:
- CarsExpressGetVehicles
- CarsExpressCreateRental
- CarsExpressGetDashboardStats

API Gateway routes:
- GET /vehicles
- POST /rentals
- GET /dashboard

S3 bucket:
- carsexpress-frontend-718897322117

IAM Role:
- CarsExpressLambdaRole

## מה כבר עובד

- האתר נטען מ־S3.
- הקטלוג מציג רכבים מ־DynamoDB דרך API Gateway ו־Lambda.
- יצירת הזמנה מהממשק עובדת.
- הזמנות נשמרות בטבלת Rentals.
- הדשבורד מציג נתוני סיכום.
- CORS הוגדר והקריאות מהדפדפן עובדות.

## מה נשאר לעשות

- לאסוף צילומי מסך להגשה.
- להכין/לעדכן מצגת סופית.
- להעלות את הקוד ל־GitHub או CodeCommit.
- להשלים מסמך פרומפטים אם רוצים להוסיף פרומפטים נוספים.
- לתרגל Live Demo.
- להגדיר Budget Alert בחשבון AWS כדי להימנע מעלויות מיותרות.

## הערה על הרשאות וגישה

לא להעביר סיסמת root. אם מישהו ממשיך את העבודה, לתת לו IAM User ייעודי עם הרשאות לשירותים הרלוונטיים בלבד: S3, Lambda, API Gateway, DynamoDB, CloudWatch, CloudShell, ו־IAM ReadOnly. לתת IAMFullAccess רק לאדם אחד ובאופן זמני אם חייבים לערוך Roles/Policies.
