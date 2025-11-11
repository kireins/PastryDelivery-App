# Quick Start Guide

## Prerequisites Check

```bash
python3 --version  # Should be 3.8+
pip --version      # Should be installed
```

## Step 1: Install Dependencies

Navigate to the backend directory and install all required packages:

```bash
cd backend
pip install -r requirements.txt
```

## Step 2: Start All Services

You'll need to open 5 terminal windows/tabs and run each service:

### Terminal 1 - API Gateway
```bash
cd backend/api_gateway
python app.py
```
Expected output:
```
 * Serving Flask app 'app'
 * Running on http://0.0.0.0:5005
 * WARNING in use a production WSGI server instead
 * WARNING: This is a development server
```

### Terminal 2 - Customer Service
```bash
cd backend/services/customer_service
python app.py
```

### Terminal 3 - Restaurant Service
```bash
cd backend/services/restaurant_service
python app.py
```

### Terminal 4 - Menu Service
```bash
cd backend/services/menu_service
python app.py
```

### Terminal 5 - Order Service
```bash
cd backend/services/order_service
python app.py
```

## Step 3: Test the API

### Option A: Using the Web Frontend

Open your browser and navigate to:
```
file:///Users/luckygirlsyndrome/Documents/College/IAE-PROJECTS/PastryDelivery-App/frontend/index.html
```

Or use a local server:
```bash
cd frontend
python3 -m http.server 8000
# Visit http://localhost:8000 in your browser
```

### Option B: Using Postman

1. Open Postman
2. Import the collection: `documentation/Pastry_Delivery_API.postman_collection.json`
3. Use the requests to test all endpoints

## Step 4: Quick Test Commands (Using curl)

### Login and Get Token
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'
```

Save the returned token and use it for subsequent requests:

### Get All Customers
```bash
TOKEN="your_token_here"
curl -X GET http://localhost:5000/api/customers \
  -H "Authorization: Bearer $TOKEN"
```

### Create an Order
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "customer_id": 1,
    "restaurant_id": 1,
    "items": [
      {"menu_id": 1, "quantity": 2},
      {"menu_id": 2, "quantity": 1}
    ],
    "delivery_address": "Jl. Merdeka No. 1, Jakarta",
    "payment_method": "credit_card"
  }'
```

---

## Verification Checklist

- [ ] All 5 services are running without errors
- [ ] API Gateway responds to `/api/health`
- [ ] Login endpoint returns a JWT token
- [ ] Can retrieve customers from API Gateway
- [ ] Can create a new order with service validation
- [ ] Frontend loads without CORS errors
- [ ] Frontend can login and display menu items

---

## Stopping the Services

To stop any service, press `Ctrl+C` in the terminal window running it.

---

## Common Port Conflicts

If you get "Address already in use" error, the port is occupied. Either:

1. Kill the process using the port
2. Change the port number in the service's `app.py`

Example (macOS/Linux):
```bash
lsof -i :5000
kill -9 <PID>
```
