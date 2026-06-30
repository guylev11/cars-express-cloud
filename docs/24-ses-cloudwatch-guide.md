# שירותי בחירה – SES ו-CloudWatch Dashboard

## שירות 1: Amazon SES (Simple Email Service)

### מטרה
שליחת מייל אישור HTML לכל לקוח לאחר יצירת הזמנה מוצלחת.

### ארכיטקטורה
```
לקוח → POST /rentals (API Gateway)
         → Lambda: CarsExpressCreateRental
              ├── כותב ל-DynamoDB (Rentals)
              └── קורא ל-send_confirmation() → SES → מייל ללקוח
```

### קבצים רלוונטיים
- `lambdas/sendConfirmation/app.py` – לוגיקת שליחת מייל HTML
- `lambdas/createRental/app.py` – קורא ל-send_confirmation() לאחר הצלחה
- `infra/lambda-dynamodb-cloudwatch-policy.json` – מכיל `ses:SendEmail`
- `aws/test-events/sendConfirmation.json` – test event

### הגדרה ב-AWS (פעם אחת)

#### שלב 1 – Verify כתובת שולח
```
AWS Console → SES → Verified identities → Create identity
בחר: Email address
הכנס: noreply@carsexpress.com (או כל כתובת שיש לכם גישה אליה)
לחץ: Create identity
אשר את המייל שמגיע לתיבה
```

#### שלב 2 – הוסף הרשאת SES ל-IAM Role
```
AWS Console → IAM → Roles → CarsExpressLambdaRole → Add permissions
בחר: Create inline policy
הדבק את תוכן infra/lambda-dynamodb-cloudwatch-policy.json
```
או דרך AWS CLI:
```bash
aws iam put-role-policy \
  --role-name CarsExpressLambdaRole \
  --policy-name CarsExpressInlinePolicy \
  --policy-document file://infra/lambda-dynamodb-cloudwatch-policy.json
```

#### שלב 3 – Environment Variable ב-Lambda
```
Lambda: CarsExpressCreateRental → Configuration → Environment variables
הוסף: SES_SENDER_EMAIL = noreply@carsexpress.com
```

#### שלב 4 – Deploy קוד מעודכן
```bash
python scripts/package_lambdas.py
# העלה dist/cars-express-lambdas.zip לשלוש הפונקציות
```

### בדיקה
1. בצע הזמנה דרך הפרונטאנד
2. בדוק קבלת מייל HTML בתיבה של customerEmail
3. בדוק CloudWatch Logs של CarsExpressCreateRental – שורת `sendConfirmation: email sent`

---

## שירות 2: CloudWatch Dashboard

### מטרה
מוניטורינג אקטיבי ויזואלי של כל שירותי המערכת – Lambda, API Gateway, DynamoDB, SES.

### הגדרה דרך AWS CLI
```bash
aws cloudwatch put-dashboard \
  --dashboard-name CarsExpress \
  --dashboard-body file://infra/cloudwatch-dashboard.json \
  --region us-east-1
```

### הגדרה דרך AWS Console
```
AWS Console → CloudWatch → Dashboards → Create dashboard
שם: CarsExpress
הוסף widgets לפי infra/cloudwatch-dashboard.json
```

### Widgets בדשבורד
| Widget | מדד | מטרה |
|--------|-----|-------|
| Lambda Invocations | Invocations (Sum) | כמות קריאות לכל function |
| Lambda Errors | Errors (Sum) | זיהוי בעיות בקוד |
| Lambda Duration | Duration (Average) | ביצועי הפונקציות |
| API Gateway | Count, 4XX, 5XX | עומס ושגיאות ב-API |
| DynamoDB | Read/Write capacity | שימוש בנתונים |
| SES | Send, Bounce | מיילים שנשלחו |

### גישה ל-Dashboard
```
https://console.aws.amazon.com/cloudwatch/home?region=us-east-1#dashboards:name=CarsExpress
```
