# API Specification Document

## Overview

This document provides detailed specifications for all API endpoints in the Pastry Delivery system.

## Base URL

```
http://localhost:5000/api
```

## Authentication

All endpoints except `/auth/login` and `/health` require JWT Bearer token:

```
Authorization: Bearer {token}
```

---

# 1. Authentication Endpoints

## 1.1 Login

**Endpoint:** `POST /auth/login`  
**Authentication:** Not Required  
**Purpose:** Obtain JWT access token

### Request

```json
{
  "username": "admin",
  "password": "password"
}
```

### Response (200 OK)

```json
{
  "success": true,
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "message": "Login successful"
}
```

### Response (401 Unauthorized)

```json
{
  "success": false,
  "message": "Invalid credentials"
}
```

---

## 1.2 Verify Token

**Endpoint:** `GET /auth/verify`  
**Authentication:** Required  
**Purpose:** Verify if current token is valid

### Response (200 OK)

```json
{
  "success": true,
  "message": "Token is valid",
  "user": "admin"
}
```

---

# 2. Customer Service (Provider)

## 2.1 Get All Customers

**Endpoint:** `GET /customers`  
**Authentication:** Required  
**Purpose:** Retrieve all customers

### Response (200 OK)

```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "phone": "081234567890",
      "created_at": "2024-11-11T10:00:00"
    },
    {
      "id": 2,
      "name": "Jane Smith",
      "email": "jane@example.com",
      "phone": "082345678901",
      "created_at": "2024-11-11T10:05:00"
    }
  ],
  "count": 2
}
```

---

## 2.2 Get Customer by ID

**Endpoint:** `GET /customers/{id}`  
**Authentication:** Required  
**Purpose:** Retrieve specific customer

### Request Parameters

| Name | Type | Description |
|------|------|-------------|
| id | integer | Customer ID |

### Response (200 OK)

```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "081234567890",
    "created_at": "2024-11-11T10:00:00"
  }
}
```

### Response (404 Not Found)

```json
{
  "success": false,
  "message": "Customer 999 not found"
}
```

---

## 2.3 Create Customer

**Endpoint:** `POST /customers`  
**Authentication:** Required  
**Purpose:** Create new customer

### Request Body

```json
{
  "name": "Budi Santoso",
  "email": "budi@example.com",
  "phone": "082134567890"
}
```

### Required Fields

| Field | Type | Description |
|-------|------|-------------|
| name | string | Customer full name |
| email | string | Email address |
| phone | string | Phone number |

### Response (201 Created)

```json
{
  "success": true,
  "message": "Customer created successfully",
  "data": {
    "id": 3,
    "name": "Budi Santoso",
    "email": "budi@example.com",
    "phone": "082134567890",
    "created_at": "2024-11-11T10:15:00"
  }
}
```

### Response (400 Bad Request)

```json
{
  "success": false,
  "message": "Missing required fields: name, email, phone"
}
```

---

## 2.4 Update Customer

**Endpoint:** `PUT /customers/{id}`  
**Authentication:** Required  
**Purpose:** Update customer information

### Request Body

```json
{
  "name": "John Updated",
  "email": "john.new@example.com",
  "phone": "082345678901"
}
```

### Response (200 OK)

```json
{
  "success": true,
  "message": "Customer updated successfully",
  "data": {
    "id": 1,
    "name": "John Updated",
    "email": "john.new@example.com",
    "phone": "082345678901",
    "created_at": "2024-11-11T10:00:00"
  }
}
```

---

## 2.5 Delete Customer

**Endpoint:** `DELETE /customers/{id}`  
**Authentication:** Required  
**Purpose:** Delete customer

### Response (200 OK)

```json
{
  "success": true,
  "message": "Customer deleted successfully",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "081234567890",
    "created_at": "2024-11-11T10:00:00"
  }
}
```

---

# 3. Restaurant Service (Provider)

## 3.1 Get All Restaurants

**Endpoint:** `GET /restaurants`  
**Authentication:** Required  
**Purpose:** Retrieve all restaurants

### Response (200 OK)

```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Pastry",
      "location": "Jakarta, Indonesia",
      "cuisine": "Pastry & Bakery",
      "created_at": "2024-11-11T10:00:00"
    }
  ],
  "count": 1
}
```

---

## 3.2 Get Restaurant by ID

**Endpoint:** `GET /restaurants/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "Pastry",
    "location": "Jakarta, Indonesia",
    "cuisine": "Pastry & Bakery",
    "created_at": "2024-11-11T10:00:00"
  }
}
```

---

## 3.3 Create Restaurant

**Endpoint:** `POST /restaurants`  
**Authentication:** Required  

### Request Body

```json
{
  "name": "Pastry Palace",
  "location": "Bandung, Indonesia",
  "cuisine": "Pastry & Bakery"
}
```

### Required Fields

| Field | Type |
|-------|------|
| name | string |
| location | string |

### Response (201 Created)

```json
{
  "success": true,
  "message": "Restaurant created successfully",
  "data": {
    "id": 2,
    "name": "Pastry Palace",
    "location": "Bandung, Indonesia",
    "cuisine": "Pastry & Bakery",
    "created_at": "2024-11-11T10:20:00"
  }
}
```

---

## 3.4 Update Restaurant

**Endpoint:** `PUT /restaurants/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "message": "Restaurant updated successfully",
  "data": { ... }
}
```

---

## 3.5 Delete Restaurant

**Endpoint:** `DELETE /restaurants/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "message": "Restaurant deleted successfully",
  "data": { ... }
}
```

---

# 4. Menu Service (Provider)

## 4.1 Get All Menus

**Endpoint:** `GET /menus`  
**Authentication:** Required  

### Response (200 OK)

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
      "created_at": "2024-11-11T10:00:00"
    },
    {
      "id": 2,
      "restaurant_id": 1,
      "name": "Strawberry Tart",
      "price": 45000,
      "description": "Fresh strawberry tart with cream",
      "created_at": "2024-11-11T10:01:00"
    }
  ],
  "count": 2
}
```

---

## 4.2 Get Menu by ID

**Endpoint:** `GET /menus/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "data": {
    "id": 1,
    "restaurant_id": 1,
    "name": "Chocolate Croissant",
    "price": 35000,
    "description": "Delicious chocolate filled croissant",
    "created_at": "2024-11-11T10:00:00"
  }
}
```

---

## 4.3 Get Restaurant Menus

**Endpoint:** `GET /menus/restaurant/{restaurant_id}`  
**Authentication:** Required  
**Purpose:** Get all menus for a specific restaurant

### Response (200 OK)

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
      "created_at": "2024-11-11T10:00:00"
    }
  ],
  "count": 1
}
```

---

## 4.4 Create Menu Item

**Endpoint:** `POST /menus`  
**Authentication:** Required  

### Request Body

```json
{
  "restaurant_id": 1,
  "name": "Blueberry Muffin",
  "price": 40000,
  "description": "Fresh blueberry muffin with buttercream frosting"
}
```

### Required Fields

| Field | Type |
|-------|------|
| restaurant_id | integer |
| name | string |
| price | integer |

### Response (201 Created)

```json
{
  "success": true,
  "message": "Menu created successfully",
  "data": {
    "id": 5,
    "restaurant_id": 1,
    "name": "Blueberry Muffin",
    "price": 40000,
    "description": "Fresh blueberry muffin with buttercream frosting",
    "created_at": "2024-11-11T10:25:00"
  }
}
```

---

## 4.5 Update Menu Item

**Endpoint:** `PUT /menus/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "message": "Menu updated successfully",
  "data": { ... }
}
```

---

## 4.6 Delete Menu Item

**Endpoint:** `DELETE /menus/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "message": "Menu deleted successfully",
  "data": { ... }
}
```

---

# 5. Order Service (Consumer)

## 5.1 Get All Orders

**Endpoint:** `GET /orders`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "data": [
    {
      "id": 1,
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
        }
      ],
      "total_price": 70000,
      "status": "pending",
      "delivery_address": "Jl. Merdeka No. 1, Jakarta",
      "payment_method": "cash",
      "created_at": "2024-11-11T10:00:00"
    }
  ],
  "count": 1
}
```

---

## 5.2 Get Order by ID

**Endpoint:** `GET /orders/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "data": {
    "id": 1,
    "customer_id": 1,
    "restaurant_id": 1,
    "customer_name": "John Doe",
    "restaurant_name": "Pastry",
    "items": [ ... ],
    "total_price": 70000,
    "status": "pending",
    "delivery_address": "Jl. Merdeka No. 1, Jakarta",
    "payment_method": "cash",
    "created_at": "2024-11-11T10:00:00"
  }
}
```

---

## 5.3 Get Customer Orders

**Endpoint:** `GET /orders/customer/{customer_id}`  
**Authentication:** Required  
**Purpose:** Get all orders for a specific customer

### Response (200 OK)

```json
{
  "success": true,
  "data": [ ... ],
  "count": 1
}
```

---

## 5.4 Create Order ⭐ (With Service Validation)

**Endpoint:** `POST /orders`  
**Authentication:** Required  
**Purpose:** Create new order with validation from other services

### Request Body

```json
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
  "delivery_address": "Jl. Gatot Subroto No. 123, Jakarta",
  "payment_method": "credit_card"
}
```

### Required Fields

| Field | Type | Description |
|-------|------|-------------|
| customer_id | integer | Valid customer ID |
| restaurant_id | integer | Valid restaurant ID |
| items | array | Array of menu items with menu_id and quantity |
| delivery_address | string | Delivery address |

### Service Validation Flow

1. **Validates Customer** → Calls Customer Service
   ```
   GET /customers/{customer_id}
   ```
   
2. **Validates Restaurant** → Calls Restaurant Service
   ```
   GET /restaurants/{restaurant_id}
   ```

3. **Validates Menu Items** → Calls Menu Service for each item
   ```
   GET /menus/{menu_id}
   ```

4. **Creates Order** → Only if all validations pass

### Response (201 Created)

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
    "delivery_address": "Jl. Gatot Subroto No. 123, Jakarta",
    "payment_method": "credit_card",
    "created_at": "2024-11-11T10:30:00"
  }
}
```

### Response (404 Not Found)

```json
{
  "success": false,
  "message": "Customer 999 not found"
}
```

### Response (400 Bad Request)

```json
{
  "success": false,
  "message": "Missing required fields: customer_id, restaurant_id, items"
}
```

---

## 5.5 Update Order Status

**Endpoint:** `PUT /orders/{id}`  
**Authentication:** Required  

### Request Body

```json
{
  "status": "confirmed"
}
```

### Valid Status Values

- `pending` - Order placed
- `confirmed` - Order confirmed by restaurant
- `delivered` - Order delivered
- `cancelled` - Order cancelled

### Response (200 OK)

```json
{
  "success": true,
  "message": "Order updated successfully",
  "data": {
    "id": 1,
    "status": "confirmed",
    ...
  }
}
```

---

## 5.6 Cancel Order

**Endpoint:** `DELETE /orders/{id}`  
**Authentication:** Required  

### Response (200 OK)

```json
{
  "success": true,
  "message": "Order cancelled successfully",
  "data": { ... }
}
```

---

# Error Response Format

All error responses follow this format:

```json
{
  "success": false,
  "message": "Error description here"
}
```

### Common HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Missing or invalid parameters |
| 401 | Unauthorized - Invalid or missing token |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error - Server error |

---

# Rate Limiting

No rate limiting implemented in development. Production should implement rate limiting per service.

---

# Pagination

Currently, all endpoints return full results. Pagination can be added in future versions.

---

# Versioning

API Version: 1.0.0

---
