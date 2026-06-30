# CarsExpress Cloud — תסריט Demo להצגה

## מטרת הדמו

להציג מערכת השכרת רכבים בענן AWS, שבה משתמש יכול לצפות ברכבים, לבצע הזמנה, והמערכת שומרת את ההזמנה ב־DynamoDB דרך API Gateway ו־Lambda.

## סדר הצגה מומלץ — 8 עד 10 דקות

### 1. פתיחת ההצגה

"בפרויקט לקחנו מערכת שתוכננה בעבר לניהול והשכרת רכבים, והעברנו אותה לארכיטקטורת ענן על AWS. המערכת כוללת Frontend שמתארח ב־S3, API Gateway, פונקציות Lambda, בסיס נתונים DynamoDB, הרשאות IAM וניטור דרך CloudWatch."

### 2. הצגת הבעיה העסקית

הבעיה: ניהול השכרות רכבים בצורה מבוזרת ולא אחידה, קושי לדעת זמינות רכבים בזמן אמת, וקושי לקבל תמונת מצב ניהולית.

הפתרון: מערכת ענן שמרכזת את נתוני הרכבים וההזמנות ומאפשרת הזמנה דיגיטלית.

### 3. הצגת ארכיטקטורה

להראות שקף/תרשים:

```text
User Browser → S3 Website → API Gateway → Lambda → DynamoDB
                                      ↓
                                  CloudWatch
```

### 4. פתיחת האתר

לפתוח את כתובת ה־S3 Static Website:

```text
http://carsexpress-frontend-718897322117.s3-website-us-east-1.amazonaws.com
```

להראות:
- סטטוס מחובר ל־API Gateway.
- קטלוג רכבים.
- סינון בסיסי.

### 5. יצירת הזמנה

לבחור רכב, למשל `car-002`.

להזין:

```text
Name: Demo User
Email: demo@example.com
Start date: 2026-12-10
End date: 2026-12-12
```

ללחוץ "בצע הזמנה".

להראות הודעת הצלחה / מספר הזמנה.

### 6. אימות ב־DynamoDB

לעבור ל־AWS Console:

```text
DynamoDB → Tables → Rentals → Explore table items → Run
```

להראות שההזמנה החדשה נשמרה.

### 7. הצגת API Gateway

להראות את ה־Routes:

```text
GET /vehicles
POST /rentals
GET /dashboard
```

### 8. הצגת Lambda

להראות את שלוש הפונקציות:

```text
CarsExpressGetVehicles
CarsExpressCreateRental
CarsExpressGetDashboardStats
```

להסביר בקצרה:
- getVehicles מחזירה קטלוג רכבים.
- createRental מבצעת ולידציה ושומרת הזמנה.
- getDashboardStats מחזירה נתוני ניהול.

### 9. הצגת CloudWatch

להראות לוג של הרצת Lambda אחת.

משפט הסבר:
"CloudWatch מאפשר לנו לראות קריאות, שגיאות וזמני ריצה של פונקציות ה־Lambda."

### 10. סיום

"המערכת מדגימה שימוש מלא בשירותי AWS מרכזיים: S3, API Gateway, Lambda, DynamoDB, IAM ו־CloudWatch, ומממשת תהליך עסקי אמיתי של יצירת הזמנה ושמירה בענן."

## גיבוי למקרה תקלה

להכין מראש:
- צילום מסך של האתר עם רכבים.
- צילום מסך של הזמנה מוצלחת.
- צילום מסך של DynamoDB Rentals.
- צילום מסך של API Gateway Routes.
- צילום מסך של Lambda functions.
