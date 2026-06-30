# CarsExpress Cloud — דו"ח בדיקות

## מטרת הבדיקות

לוודא שהמערכת עובדת מקצה לקצה: ממשק משתמש, API, Lambda, בסיס נתונים, והרשאות.

## בדיקות Backend / Lambda

| בדיקה | תיאור | תוצאה צפויה | תוצאה בפועל |
|---|---|---|---|
| GetVehicles | קריאת רכבים מ־DynamoDB | 200 + רשימת רכבים | עבר |
| CreateRental valid | יצירת הזמנה תקינה | 201 Created | עבר |
| CreateRental overlap | יצירת הזמנה חופפת | 409 Conflict | עבר |
| GetDashboardStats | קריאת נתוני דשבורד | 200 + סטטיסטיקות | עבר |

## בדיקות API Gateway

| Endpoint | Method | תוצאה צפויה | תוצאה בפועל |
|---|---|---|---|
| `/vehicles` | GET | רשימת רכבים | עבר |
| `/rentals` | POST | יצירת הזמנה | עבר |
| `/dashboard` | GET | נתוני דשבורד | עבר |

## בדיקות Frontend

| בדיקה | תוצאה צפויה | תוצאה בפועל |
|---|---|---|
| טעינת האתר מ־S3 | האתר נטען | עבר |
| טעינת קטלוג רכבים | מוצגים 3 רכבים | עבר |
| יצירת הזמנה | מופיע rentalId חדש | עבר |
| שמירה ב־DynamoDB | רשומה חדשה ב־Rentals | עבר |
| רענון דשבורד | נתונים עדכניים | עבר |

## תקלות שטופלו

| תקלה | סיבה | פתרון |
|---|---|---|
| Lambda timeout | Timeout ברירת מחדל של 3 שניות | שינוי ל־15 שניות ו־256MB |
| API routes החזירו Missing required fields | כל ה־Routes חוברו בטעות לאותו Integration | יצירת Integrations נפרדים וחיבור לכל Lambda |
| Frontend הציג Failed to fetch | פתיחה מקומית / CORS / מקור לא מתאים | אירוח האתר ב־S3 והגדרת CORS |
| DynamoDB JSON שגוי | המסך דרש DynamoDB JSON ולא JSON רגיל | טעינה דרך CloudShell batch-write-item |

## מסקנה

המערכת עברה בדיקות מקצה לקצה ומדגימה תהליך מלא: משתמש מבצע פעולה בממשק, הבקשה עוברת דרך API Gateway, Lambda מפעילה לוגיקה עסקית, והנתונים נשמרים ב־DynamoDB.
