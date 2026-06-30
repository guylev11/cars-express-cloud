# הכנה להעלאה ל-AWS Lambda

בשלב 2 הקוד כבר כתוב כך שיוכל לרוץ גם מקומית וגם ב-AWS.

## שמות פונקציות Lambda מומלצים

| פונקציה ב-AWS | Handler |
|---|---|
| CarsExpressGetVehicles | `lambdas.getVehicles.app.handler` |
| CarsExpressCreateRental | `lambdas.createRental.app.handler` |
| CarsExpressGetDashboardStats | `lambdas.getDashboardStats.app.handler` |

## Runtime מומלץ

Python 3.12 או Python 3.11.

## משתני סביבה ל-AWS

להגדיר בכל פונקציית Lambda:

| משתנה | ערך |
|---|---|
| RUN_MODE | `aws` |
| VEHICLES_TABLE | `Vehicles` או שם הטבלה שתיצרו |
| RENTALS_TABLE | `Rentals` או שם הטבלה שתיצרו |

## הרשאות IAM נדרשות

ל-Role של Lambda צריך לאפשר:

- קריאה מטבלת Vehicles.
- קריאה וכתיבה לטבלת Rentals.
- כתיבת logs ל-CloudWatch.

דוגמה עקרונית למדיניות:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "dynamodb:GetItem",
        "dynamodb:Scan",
        "dynamodb:PutItem"
      ],
      "Resource": [
        "arn:aws:dynamodb:*:*:table/Vehicles",
        "arn:aws:dynamodb:*:*:table/Rentals"
      ]
    },
    {
      "Effect": "Allow",
      "Action": [
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents"
      ],
      "Resource": "*"
    }
  ]
}
```

## הערה חשובה

בשלב AWS נוודא שהשמות של הטבלאות בקונסולה תואמים בדיוק למשתני הסביבה. אם שם הטבלה שונה, Lambda תחזיר שגיאה ב-CloudWatch.
