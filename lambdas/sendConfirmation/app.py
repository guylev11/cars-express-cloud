from __future__ import annotations

import os
from typing import Any, Dict

import boto3


SENDER_EMAIL = os.environ.get("SES_SENDER_EMAIL", "noreply@carsexpress.com")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")


def _build_html_body(rental: Dict[str, Any], vehicle: Dict[str, Any]) -> str:
    vehicle_desc = f"{vehicle.get('manufacturer', '')} {vehicle.get('model', '')}".strip()
    price_per_day = vehicle.get("pricePerDay", 0)
    try:
        from datetime import date
        start = date.fromisoformat(rental["startDate"])
        end = date.fromisoformat(rental["endDate"])
        days = (end - start).days
        total = days * float(price_per_day)
        total_str = f"₪{total:,.0f}"
        days_str = str(days)
    except Exception:
        days_str = "N/A"
        total_str = "N/A"

    return f"""
<!DOCTYPE html>
<html dir="rtl" lang="he">
<head>
  <meta charset="UTF-8">
  <style>
    body {{ font-family: Arial, sans-serif; background: #f5f5f5; margin: 0; padding: 20px; direction: rtl; }}
    .container {{ max-width: 600px; margin: 0 auto; background: white; border-radius: 8px;
                  padding: 32px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
    h1 {{ color: #1a73e8; font-size: 24px; margin-bottom: 8px; }}
    .badge {{ display: inline-block; background: #34a853; color: white; padding: 4px 12px;
              border-radius: 12px; font-size: 14px; margin-bottom: 24px; }}
    table {{ width: 100%; border-collapse: collapse; margin: 16px 0; }}
    td {{ padding: 10px 12px; border-bottom: 1px solid #e8e8e8; font-size: 15px; }}
    td:first-child {{ font-weight: bold; color: #555; width: 40%; }}
    .total-row td {{ font-size: 17px; font-weight: bold; color: #1a73e8; border-bottom: none; }}
    .footer {{ margin-top: 24px; font-size: 13px; color: #888; text-align: center; }}
  </style>
</head>
<body>
  <div class="container">
    <h1>CarsExpress – אישור הזמנה</h1>
    <span class="badge">מאושר</span>
    <p>שלום {rental.get('customerName', '')},</p>
    <p>הזמנתך התקבלה בהצלחה! להלן פרטי ההזמנה:</p>
    <table>
      <tr><td>מספר הזמנה</td><td>{rental.get('rentalId', '')}</td></tr>
      <tr><td>רכב</td><td>{vehicle_desc}</td></tr>
      <tr><td>סניף איסוף</td><td>{vehicle.get('branch', '')}</td></tr>
      <tr><td>תאריך התחלה</td><td>{rental.get('startDate', '')}</td></tr>
      <tr><td>תאריך סיום</td><td>{rental.get('endDate', '')}</td></tr>
      <tr><td>מספר ימים</td><td>{days_str}</td></tr>
      <tr><td>מחיר ליום</td><td>₪{float(price_per_day):,.0f}</td></tr>
      <tr class="total-row"><td>סה"כ לתשלום</td><td>{total_str}</td></tr>
    </table>
    <p>נשמח לראותך! לכל שאלה צור קשר עם הסניף.</p>
    <div class="footer">CarsExpress – מערכת ענן לניהול השכרת רכבים</div>
  </div>
</body>
</html>
"""


def send_confirmation(rental: Dict[str, Any], vehicle: Dict[str, Any]) -> bool:
    """Send a booking confirmation email via SES. Returns True on success."""
    customer_email = rental.get("customerEmail", "")
    if not customer_email:
        print("sendConfirmation: no customerEmail, skipping")
        return False

    ses = boto3.client("ses", region_name=AWS_REGION)
    html_body = _build_html_body(rental, vehicle)
    vehicle_desc = f"{vehicle.get('manufacturer', '')} {vehicle.get('model', '')}".strip()

    try:
        ses.send_email(
            Source=SENDER_EMAIL,
            Destination={"ToAddresses": [customer_email]},
            Message={
                "Subject": {
                    "Data": f"אישור הזמנה #{rental.get('rentalId', '')} – CarsExpress",
                    "Charset": "UTF-8",
                },
                "Body": {
                    "Html": {"Data": html_body, "Charset": "UTF-8"},
                    "Text": {
                        "Data": (
                            f"שלום {rental.get('customerName', '')},\n"
                            f"הזמנתך לרכב {vehicle_desc} אושרה.\n"
                            f"מספר הזמנה: {rental.get('rentalId', '')}\n"
                            f"תאריכים: {rental.get('startDate', '')} עד {rental.get('endDate', '')}\n"
                        ),
                        "Charset": "UTF-8",
                    },
                },
            },
        )
        print(f"sendConfirmation: email sent to {customer_email}")
        return True
    except Exception as exc:
        print(f"sendConfirmation: SES error – {exc}")
        return False


def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """Standalone Lambda entry point (can also be called directly from createRental)."""
    rental = event.get("rental", {})
    vehicle = event.get("vehicle", {})
    success = send_confirmation(rental, vehicle)
    return {"sent": success}
