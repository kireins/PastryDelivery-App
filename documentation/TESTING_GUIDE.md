# Testing Guide

This guide provides step-by-step instructions for testing the Pastry Delivery API.

## Prerequisites

- All 5 services are running
- Postman installed (optional, can use curl)
- Token from login endpoint

---

## Test Scenario 1: Complete Order Flow

### Step 1: Login

**Request:**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'
```

**Expected Response:**
```json
{
  "success": true,
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "message": "Login successful"
}
```

**Save the token for use in subsequent requests**

---

### Step 2: Get Available Restaurants

**Request:**
```bash
curl -X GET http://localhost:5000/api/restaurants \
  -H "Authorization: Bearer {token}"
```

**Expected Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Pastry",
      "location": "Jakarta, Indonesia",
      "cuisine": "Pastry & Bakery",
      "created_at": "..."
    }
  ],
  "count": 1
}
```

---

### Step 3: Get Menu for Restaurant

**Request:**
```bash
curl -X GET http://localhost:5000/api/menus/restaurant/1 \
  -H "Authorization: Bearer {token}"
```

**Expected Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "restaurant_id": 1,
      "name": "Chocolate Croissant",
      "price": 35000,
      "description": "Delicious chocolate filled croissant",
      "created_at": "..."
    },
    ...
  ],
  "count": 4
}
```

---

### Step 4: Get Existing Customer

**Request:**
```bash
curl -X GET http://localhost:5000/api/customers/1 \
  -H "Authorization: Bearer {token}"
```

**Expected Response:**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "081234567890",
    "created_at": "..."
  }
}
```

---

### Step 5: Create Order (SERVICE INTEGRATION TEST) ⭐

This is the key test showing Order Service calling other services.

**Request:**
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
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

**Expected Response (201 Created):**
```json
{
  "success": true,
  "message": "Order created successfully",
  "data": {
    "id": 2,
    "customer_id": 1,
    "restaurant_id": 1,
    "customer_name": "John Doe",
    "restaurant_name": "Pastry",
    "items": [
      {
        "menu_id": 1,
        "name": "Chocolate Croissant",
        "quantity": 2,
        "price": 35000
      },
      {
        "menu_id": 2,
        "name": "Strawberry Tart",
        "quantity": 1,
        "price": 45000
      }
    ],
    "total_price": 115000,
    "status": "pending",
    "delivery_address": "Jl. Merdeka No. 1, Jakarta",
    "payment_method": "credit_card",
    "created_at": "..."
  }
}
```

**What Happens Behind the Scenes:**
1. Order Service receives request
2. Validates customer_id=1 exists (calls Customer Service)
3. Validates restaurant_id=1 exists (calls Restaurant Service)
4. Validates menu_id=1 exists and gets price (calls Menu Service)
5. Validates menu_id=2 exists and gets price (calls Menu Service)
6. Creates order with validated data

---

### Step 6: Update Order Status

**Request:**
```bash
curl -X PUT http://localhost:5000/api/orders/2 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{"status":"confirmed"}'
```

**Expected Response (200 OK):**
```json
{
  "success": true,
  "message": "Order updated successfully",
  "data": {
    "id": 2,
    "status": "confirmed",
    ...
  }
}
```

---

### Step 7: Retrieve Order

**Request:**
```bash
curl -X GET http://localhost:5000/api/orders/2 \
  -H "Authorization: Bearer {token}"
```

**Expected Response:**
```json
{
  "success": true,
  "data": {
    "id": 2,
    "customer_id": 1,
    "status": "confirmed",
    ...
  }
}
```

---

## Test Scenario 2: Error Handling

### Test 2.1: Invalid Customer ID

**Request:**
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{
    "customer_id": 999,
    "restaurant_id": 1,
    "items": [{"menu_id": 1, "quantity": 1}],
    "delivery_address": "Jl. Test",
    "payment_method": "cash"
  }'
```

**Expected Response (404):**
```json
{
  "success": false,
  "message": "Customer 999 not found"
}
```

---

### Test 2.2: Invalid Menu ID

**Request:**
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{
    "customer_id": 1,
    "restaurant_id": 1,
    "items": [{"menu_id": 999, "quantity": 1}],
    "delivery_address": "Jl. Test",
    "payment_method": "cash"
  }'
```

**Expected Response (404):**
```json
{
  "success": false,
  "message": "Menu 999 not found"
}
```

---

### Test 2.3: Missing Required Fields

**Request:**
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{"customer_id": 1}'
```

**Expected Response (400):**
```json
{
  "success": false,
  "message": "Missing required fields: customer_id, restaurant_id, items"
}
```

---

### Test 2.4: Invalid Token

**Request:**
```bash
curl -X GET http://localhost:5000/api/customers \
  -H "Authorization: Bearer invalid_token"
```

**Expected Response (401):**
```
Unauthorized
```

---

## Test Scenario 3: CRUD Operations

### Customer CRUD

#### Create
```bash
curl -X POST http://localhost:5000/api/customers \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{
    "name": "New Customer",
    "email": "new@example.com",
    "phone": "083456789012"
  }'
```

#### Read
```bash
curl -X GET http://localhost:5000/api/customers/1 \
  -H "Authorization: Bearer {token}"
```

#### Update
```bash
curl -X PUT http://localhost:5000/api/customers/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{
    "name": "Updated Name",
    "email": "updated@example.com"
  }'
```

#### Delete
```bash
curl -X DELETE http://localhost:5000/api/customers/3 \
  -H "Authorization: Bearer {token}"
```

---

### Menu CRUD

#### Create
```bash
curl -X POST http://localhost:5000/api/menus \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{
    "restaurant_id": 1,
    "name": "New Pastry",
    "price": 50000,
    "description": "Delicious new pastry"
  }'
```

#### Read
```bash
curl -X GET http://localhost:5000/api/menus/1 \
  -H "Authorization: Bearer {token}"
```

#### Update
```bash
curl -X PUT http://localhost:5000/api/menus/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {token}" \
  -d '{"price": 55000}'
```

#### Delete
```bash
curl -X DELETE http://localhost:5000/api/menus/5 \
  -H "Authorization: Bearer {token}"
```

---

## Test Scenario 4: Service Health Check

### API Gateway Health
```bash
curl -X GET http://localhost:5000/api/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "message": "API Gateway is running"
}
```

### Service Info
```bash
curl http://localhost:5000
```

**Expected Response:**
```json
{
  "name": "Pastry Delivery API Gateway",
  "version": "1.0.0",
  "description": "Microservices API Gateway for Pastry Food Delivery",
  "auth": "JWT",
  "services": {
    "customer": "http://localhost:5001",
    "restaurant": "http://localhost:5002",
    "menu": "http://localhost:5003",
    "order": "http://localhost:5004"
  }
}
```

---

## Frontend Testing

### 1. Login Test
- Click "Login" button
- Enter username: `admin`, password: `password`
- Verify token appears in header
- Verify "Logout" button appears

### 2. Menu Display Test
- Verify menu items are displayed
- Check that all 4 items appear (Chocolate Croissant, Strawberry Tart, Vanilla Donut, Matcha Cake)
- Verify prices are correct

### 3. Cart Test
- Click "Add to Cart" on multiple items
- Verify items appear in sidebar
- Verify quantity increases if adding same item twice
- Verify subtotal, tax, and total calculate correctly
- Test "Remove" button on items

### 4. Order Placement Test
- Fill in delivery details
- Select payment method
- Click "Place Order"
- Verify success message appears
- Verify order appears in order history

### 5. Order History Test
- Verify placed orders appear at bottom
- Verify order details are correct
- Verify status is "pending"

---

## Performance Testing

### Load Test - Create Multiple Orders

```bash
#!/bin/bash
TOKEN="your_token"

for i in {1..10}; do
  curl -X POST http://localhost:5000/api/orders \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{
      \"customer_id\": 1,
      \"restaurant_id\": 1,
      \"items\": [{\"menu_id\": 1, \"quantity\": 1}],
      \"delivery_address\": \"Test Address $i\",
      \"payment_method\": \"cash\"
    }"
  echo "Order $i created"
done
```

Expected: All orders should complete within reasonable time

---

## Verification Checklist

- [ ] Login returns valid JWT token
- [ ] Token can be used for authenticated requests
- [ ] Service validates customer exists before creating order
- [ ] Service validates restaurant exists before creating order
- [ ] Service validates menu items exist before creating order
- [ ] Orders show customer_name from Customer Service
- [ ] Orders show restaurant_name from Restaurant Service
- [ ] Orders show menu names and prices from Menu Service
- [ ] Order total price calculated correctly
- [ ] Invalid customer_id returns 404
- [ ] Invalid menu_id returns 404
- [ ] Missing fields return 400
- [ ] Frontend displays menu items
- [ ] Frontend can place order via API
- [ ] Frontend shows order history
- [ ] All CRUD operations work for customers, restaurants, menus
- [ ] Order status can be updated
- [ ] Orders can be cancelled

---

## Test Results

Record your test results here:

| Test | Status | Notes |
|------|--------|-------|
| Login | ✓ PASS | |
| Get Customers | ✓ PASS | |
| Create Order | ✓ PASS | Validates customer, restaurant, menu |
| Invalid Customer | ✓ PASS | Returns 404 |
| Frontend Menu | ✓ PASS | All 4 items display |
| Frontend Order | ✓ PASS | Order created successfully |

---

