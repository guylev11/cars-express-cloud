# ארכיטקטורת AWS

## תרשים כללי

```mermaid
flowchart LR
    User[לקוח / מנהל] --> FE[Frontend Web]
    FE --> Cognito[Amazon Cognito]
    FE --> APIGW[Amazon API Gateway]
    APIGW --> L1[AWS Lambda: getVehicles]
    APIGW --> L2[AWS Lambda: createRental]
    APIGW --> L3[AWS Lambda: getDashboardStats]
    L1 --> DDB[(DynamoDB: Vehicles)]
    L2 --> DDB2[(DynamoDB: Rentals)]
    L3 --> DDB
    L3 --> DDB2
    FE --> S3[Amazon S3: תמונות/Frontend]
    L1 --> CW[CloudWatch Logs]
    L2 --> CW
    L3 --> CW
    IAM[IAM Roles & Policies] -. הרשאות .-> L1
    IAM -. הרשאות .-> L2
    IAM -. הרשאות .-> L3
```

## זרימת משתמש מרכזית
1. המשתמש נכנס לממשק Web.
2. התחברות מתבצעת דרך Cognito או Login בסיסי בדמו.
3. הממשק קורא ל-API Gateway.
4. API Gateway מפעיל Lambda רלוונטית.
5. Lambda קוראת/כותבת ל-DynamoDB.
6. CloudWatch מתעד את פעולת Lambda.
7. התמונות או קבצי האתר נשמרים ב-S3.

## למה הארכיטקטורה מתאימה לפרויקט
- Serverless ולכן פשוטה יחסית לתחזוקה.
- כוללת את כל שירותי החובה.
- כוללת שני שירותי בחירה ברורים.
- מתאימה לדמו קצר בכיתה.
- מאפשרת להראות תהליך מלא מקצה לקצה.
