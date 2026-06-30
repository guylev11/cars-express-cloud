# Checklist לשלב 3 — AWS

## לפני מעבר לשלב 3

- [ ] שלב 2 עבר: `python validation/validate_stage2.py`
- [ ] קיים zip ב-`dist/cars-express-lambdas.zip`
- [ ] קיימים קבצי seed ב-`aws/seed-*.json`

## DynamoDB

- [ ] נוצרה טבלת `Vehicles` עם Partition key: `vehicleId`
- [ ] נוצרה טבלת `Rentals` עם Partition key: `rentalId`
- [ ] נטענו נתוני רכבים
- [ ] נטענה הזמנת דמו אחת

## Lambda

- [ ] נוצרה פונקציית `CarsExpressGetVehicles`
- [ ] נוצרה פונקציית `CarsExpressCreateRental`
- [ ] נוצרה פונקציית `CarsExpressGetDashboardStats`
- [ ] הוגדר Runtime Python 3.11/3.12
- [ ] הועלה zip לכל פונקציה
- [ ] הוגדר Handler נכון לכל פונקציה
- [ ] הוגדרו משתני סביבה

## IAM

- [ ] ל-Lambda יש הרשאות DynamoDB
- [ ] ל-Lambda יש הרשאות CloudWatch Logs

## בדיקות Lambda

- [ ] getVehicles מחזירה רכבים
- [ ] createRental-valid יוצרת הזמנה
- [ ] createRental-overlap מחזירה 409
- [ ] getDashboardStats מחזירה נתוני דשבורד

## API Gateway

- [ ] נוצר API
- [ ] נוצר route `GET /vehicles`
- [ ] נוצר route `POST /rentals`
- [ ] נוצר route `GET /dashboard`
- [ ] הופעל CORS
- [ ] בוצע Deploy
- [ ] יש URL עובד ל-API

## מעבר לשלב 4

אפשר לעבור ל-Frontend רק אחרי ששלושת ה-endpoints עובדים דרך API Gateway.
