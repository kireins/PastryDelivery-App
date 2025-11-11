# 🥐 Pastry Delivery - Food Delivery System

A microservices-based food delivery application for the Pastry restaurant built with Flask, featuring JWT authentication, API Gateway, and service-to-service communication.

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Technologies](#technologies)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Service Integration](#service-integration)
- [Frontend Usage](#frontend-usage)
- [Troubleshooting](#troubleshooting)

---

## Project Overview

This application demonstrates microservices architecture with the following key features:

✅ **4 Independent Microservices:**
- **Customer Service** (Provider) - Manages customer data
- **Restaurant Service** (Provider) - Manages restaurant information
- **Menu Service** (Provider) - Manages menu items
- **Order Service** (Consumer) - Manages orders with service validation

✅ **API Gateway with JWT Authentication** - Central entry point for all requests

✅ **Service-to-Service Communication** - Order Service validates data from other services

✅ **RESTful API** - JSON-based API endpoints

✅ **Web Frontend** - HTML/CSS interface for ordering

✅ **Postman Documentation** - Complete API documentation

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend (HTML/CSS)                          │
│                    http://localhost:3000                         │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────────────┐
│              API Gateway (Port 5000)                             │
│        - JWT Authentication                                      │
│        - Request Routing & Validation                            │
│        - Service Integration                                     │
└─────────────────────────────────────────────────────────────────┘
    │                   │                    │                  │
    ↓                   ↓                    ↓                  ↓
┌────────────┐  ┌──────────────┐  ┌─────────────┐  ┌──────────────┐
│ Customer   │  │ Restaurant   │  │   Menu      │  │   Order      │
│ Service    │  │   Service    │  │  Service    │  │  Service     │
│(Port 5001) │  │ (Port 5002)  │  │(Port 5003)  │  │(Port 5004)   │
│            │  │              │  │             │  │              │
│ Provider   │  │  Provider    │  │  Provider   │  │  Consumer    │
│ - CRUD ops │  │ - CRUD ops   │  │ - CRUD ops  │  │ - Validates  │
│            │  │              │  │             │  │   data from  │
│            │  │              │  │             │  │   all 3      │
└────────────┘  └──────────────┘  └─────────────┘  └──────────────┘
```

---

## Technologies

- **Backend Framework:** Flask 3.0.0
- **Authentication:** Flask-JWT-Extended 4.5.3
- **CORS Support:** Flask-CORS 4.0.0
- **HTTP Requests:** requests 2.31.0
- **Environment:** python-dotenv 1.0.0
- **Database:** In-memory (can be extended to SQLAlchemy)

---

## Prerequisites

- Python 3.8+
- pip (Python Package Manager)
- Optional: Postman for API testing

---

## Installation & Setup

### 1. Clone/Navigate to Project Directory

```bash
cd /Users/luckygirlsyndrome/Documents/College/IAE-PROJECTS/PastryDelivery-App
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Configure Environment Variables

The `.env` file is pre-configured with:
- `JWT_SECRET_KEY=your_secret_key_pastry_delivery_2025`
- Service URLs for all microservices

You can modify these if needed.

---

## Running the Application

### Start All Services (Terminal)

Open separate terminal windows for each service:

**Terminal 1 - API Gateway (Port 5000):**
```bash
cd backend/api_gateway
python app.py
```

**Terminal 2 - Customer Service (Port 5001):**
```bash
cd backend/services/customer_service
python app.py
```

**Terminal 3 - Restaurant Service (Port 5002):**
```bash
cd backend/services/restaurant_service
python app.py
```

**Terminal 4 - Menu Service (Port 5003):**
```bash
cd backend/services/menu_service
python app.py
```

**Terminal 5 - Order Service (Port 5004):**
```bash
cd backend/services/order_service
python app.py
```

### Access the Frontend

Open your browser and navigate to:
```
file:///Users/luckygirlsyndrome/Documents/College/IAE-PROJECTS/PastryDelivery-App/frontend/index.html
```

Or use a simple HTTP server:
```bash
cd frontend
python3 -m http.server 8000
# Then visit http://localhost:8000
```

---

## API Documentation

### Authentication Endpoints

#### 1. Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "password"
}

Response:
{
  "success": true,
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "message": "Login successful"
}
```

#### 2. Verify Token
```http
GET /api/auth/verify
Authorization: Bearer {token}

Response:
{
  "success": true,
  "message": "Token is valid",
  "user": "admin"
}
```

---

### Customer Service Endpoints

#### Get All Customers
```http
GET /api/customers
Authorization: Bearer {token}
```

#### Get Specific Customer
```http
GET /api/customers/{customer_id}
Authorization: Bearer {token}
```

#### Create Customer
```http
POST /api/customers
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "081234567890"
}
```

#### Update Customer
```http
PUT /api/customers/{customer_id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "John Updated",
  "email": "john.new@example.com",
  "phone": "082345678901"
}
```

#### Delete Customer
```http
DELETE /api/customers/{customer_id}
Authorization: Bearer {token}
```

---

### Restaurant Service Endpoints

#### Get All Restaurants
```http
GET /api/restaurants
Authorization: Bearer {token}
```

#### Get Specific Restaurant
```http
GET /api/restaurants/{restaurant_id}
Authorization: Bearer {token}
```

#### Create Restaurant
```http
POST /api/restaurants
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Pastry Palace",
  "location": "Jakarta, Indonesia",
  "cuisine": "Pastry & Bakery"
}
```

#### Update Restaurant
```http
PUT /api/restaurants/{restaurant_id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Pastry Palace Updated",
  "location": "Jakarta, Indonesia",
  "cuisine": "Premium Pastry & Bakery"
}
```

#### Delete Restaurant
```http
DELETE /api/restaurants/{restaurant_id}
Authorization: Bearer {token}
```

---

### Menu Service Endpoints

#### Get All Menus
```http
GET /api/menus
Authorization: Bearer {token}
```

#### Get Menu by ID
```http
GET /api/menus/{menu_id}
Authorization: Bearer {token}
```

#### Get Restaurant Menus
```http
GET /api/menus/restaurant/{restaurant_id}
Authorization: Bearer {token}
```

#### Create Menu Item
```http
POST /api/menus
Authorization: Bearer {token}
Content-Type: application/json

{
  "restaurant_id": 1,
  "name": "Chocolate Croissant",
  "price": 35000,
  "description": "Delicious chocolate filled croissant"
}
```

#### Update Menu Item
```http
PUT /api/menus/{menu_id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "Premium Chocolate Croissant",
  "price": 45000,
  "description": "Premium chocolate filled croissant"
}
```

#### Delete Menu Item
```http
DELETE /api/menus/{menu_id}
Authorization: Bearer {token}
```

---

### Order Service Endpoints

#### Get All Orders
```http
GET /api/orders
Authorization: Bearer {token}
```

#### Get Order by ID
```http
GET /api/orders/{order_id}
Authorization: Bearer {token}
```

#### Get Customer Orders
```http
GET /api/orders/customer/{customer_id}
Authorization: Bearer {token}
```

#### Create Order ⭐ (Consumer Service - Validates Other Services)
```http
POST /api/orders
Authorization: Bearer {token}
Content-Type: application/json

{
  "customer_id": 1,
  "restaurant_id": 1,
  "items": [
    {
      "menu_id": 1,
      "quantity": 2
    },
    {
      "menu_id": 2,
      "quantity": 1
    }
  ],
  "delivery_address": "Jl. Merdeka No. 1, Jakarta",
  "payment_method": "credit_card"
}

Response:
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
    "created_at": "2024-11-11T10:30:00"
  }
}
```

#### Update Order Status
```http
PUT /api/orders/{order_id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "status": "confirmed"
}
```

#### Cancel Order
```http
DELETE /api/orders/{order_id}
Authorization: Bearer {token}
```

---

## Service Integration

### How Order Service Works (Consumer Pattern)

When creating an order, the Order Service:

1. **Validates Customer** - Calls Customer Service
   ```
   GET /customers/{customer_id}
   ```

2. **Validates Restaurant** - Calls Restaurant Service
   ```
   GET /restaurants/{restaurant_id}
   ```

3. **Validates Menu Items** - Calls Menu Service for each item
   ```
   GET /menus/{menu_id}
   ```

4. **Creates Order** - Only if all validations pass

Example flow:
```
API Gateway → Order Service
              ├─ GET Customer Service → validates customer exists
              ├─ GET Restaurant Service → validates restaurant exists
              ├─ GET Menu Service (for each item) → validates menu items
              └─ Creates Order if all valid
```

---

## Frontend Usage

### Login
1. Click the **"Login"** button
2. Enter credentials (default: admin/password)
3. You'll receive a JWT token that's stored in localStorage

### Browse Menu
- Available pastries are displayed in a grid
- Click **"Add to Cart"** to add items to your order

### Order Summary
- View items in the sidebar
- See subtotal, tax, and total price
- Remove items as needed

### Place Order
1. Fill in delivery details:
   - Customer Name
   - Email Address
   - Phone Number
   - Delivery Address
   - Payment Method

2. Click **"Place Order"**
3. Order will be validated and created

### View Orders
- Your orders appear at the bottom of the page
- Shows order status: Pending, Confirmed, Delivered

---

## Default Data

### Customers
- **ID 1:** John Doe (john@example.com, 081234567890)
- **ID 2:** Jane Smith (jane@example.com, 082345678901)

### Restaurant
- **ID 1:** Pastry (Jakarta, Indonesia)

### Menu Items (Restaurant ID: 1)
| ID | Name | Price |
|----|------|-------|
| 1 | Chocolate Croissant | Rp 35.000 |
| 2 | Strawberry Tart | Rp 45.000 |
| 3 | Vanilla Donut | Rp 25.000 |
| 4 | Matcha Cake | Rp 55.000 |

---

## Importing to Postman

1. Open Postman
2. Click **"Import"** → **"Upload Files"**
3. Select `documentation/Pastry_Delivery_API.postman_collection.json`
4. Set the environment variables:
   - `baseUrl` = `http://localhost:5000/api`
   - `token` = (obtained from login request)

---

## Troubleshooting

### Issue: Services not connecting
**Solution:** Ensure all services are running on correct ports
- API Gateway: 5000
- Customer Service: 5001
- Restaurant Service: 5002
- Menu Service: 5003
- Order Service: 5004

### Issue: JWT Token Error
**Solution:** Login first to get a valid token, then use it in headers

### Issue: CORS Error in Frontend
**Solution:** Flask-CORS is enabled. Make sure you're using correct API Gateway URL

### Issue: Order Creation Fails
**Solution:** Verify that customer_id, restaurant_id, and all menu_ids exist before creating an order

### Issue: Port Already in Use
**Solution:** Kill the process using the port or change the port number in app.py

```bash
# macOS/Linux
lsof -i :5000
kill -9 <PID>
```

---

## Project Structure

```
PastryDelivery-App/
├── backend/
│   ├── api_gateway/
│   │   └── app.py              # API Gateway with JWT auth
│   ├── services/
│   │   ├── customer_service/
│   │   │   └── app.py          # Customer CRUD (Provider)
│   │   ├── restaurant_service/
│   │   │   └── app.py          # Restaurant CRUD (Provider)
│   │   ├── menu_service/
│   │   │   └── app.py          # Menu CRUD (Provider)
│   │   └── order_service/
│   │       └── app.py          # Order management (Consumer)
│   ├── requirements.txt        # Python dependencies
│   └── .env                    # Environment variables
├── frontend/
│   └── index.html              # Web interface
└── documentation/
    ├── README.md               # This file
    └── Pastry_Delivery_API.postman_collection.json
```

---

## Key Concepts Demonstrated

✅ **Microservices Architecture** - 4 independent services with single responsibility

✅ **API Gateway Pattern** - Central point for routing and authentication

✅ **Provider/Consumer Pattern** - Services as both providers and consumers

✅ **JWT Authentication** - Secure token-based authentication

✅ **Service-to-Service Communication** - Order Service calls other services

✅ **REST API** - Standard JSON-based API design

✅ **Frontend Integration** - Web application consuming the API

---

## License

MIT License - Free to use and modify

---

## Support

For issues or questions, refer to the API documentation or check service logs for detailed error messages.

---

**Made with ❤️ for Pastry Delivery Service**
