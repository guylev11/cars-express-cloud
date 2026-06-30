# Stage 4 - Frontend connected to AWS API Gateway

The frontend is now configured to use the deployed API Gateway endpoint:

```text
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com
```

Expected working API endpoints:

```text
GET  /vehicles
POST /rentals
GET  /dashboard
```

Manual browser checks:

```text
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com/vehicles
https://xbr3z7bj44.execute-api.us-east-1.amazonaws.com/dashboard
```

Local frontend test:

Open `frontend/index.html` in a browser or serve the `frontend` folder using any static web server.

Demo flow:

1. Open the frontend.
2. Verify status says connected to API Gateway.
3. Confirm the vehicle catalog loads from DynamoDB through API Gateway and Lambda.
4. Select a vehicle.
5. Create a rental with future dates.
6. Verify success message with a rental ID.
7. Open DynamoDB `Rentals` table and confirm the new item exists.
8. Refresh dashboard and verify active rentals count updates.

