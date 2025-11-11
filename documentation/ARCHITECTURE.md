# Architecture & Design Documentation

## System Architecture Overview

### Layered Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                            │
│              Frontend (HTML/CSS/JavaScript)                       │
│         Pastry Delivery Web Application (Port 8000)              │
└──────────────────┬──────────────────────────────────────────────┘
                   │
                   │ HTTP/REST with JWT Auth
                   ↓
┌──────────────────────────────────────────────────────────────────┐
│                    GATEWAY LAYER                                  │
│         API Gateway (Port 5000)                                  │
│  - Authentication (JWT)                                           │
│  - Request Routing                                                │
│  - Response Aggregation                                           │
│  - CORS Handling                                                  │
└──────────────────────────────────────────────────────────────────┘
    │          │              │              │
    │          │              │              │
    ↓          ↓              ↓              ↓
┌────────┐  ┌────────┐    ┌────────┐   ┌────────┐
│Customer│  │Restaur.│    │  Menu  │   │ Order  │
│Service │  │Service │    │Service │   │Service │
│Port 5001  │Port 5002  │Port 5003│  │Port 5004
└────────┘  └────────┘    └────────┘   └────────┘
PROVIDER    PROVIDER      PROVIDER     CONSUMER
```

---

## Microservices Details

### 1. API Gateway (Port 5000)

**Role:** Entry Point & Router

**Responsibilities:**
- Authentication & Authorization (JWT)
- Request validation
- Routing to appropriate services
- Response formatting
- Error handling
- CORS support

**Technology:**
- Flask with Flask-JWT-Extended
- Flask-CORS for cross-origin requests

**Key Features:**
- Centralized token management
- Service discovery
- Request/response transformation

---

### 2. Customer Service (Port 5001)

**Role:** Provider Service

**Responsibilities:**
- Manage customer data
- CRUD operations on customers
- Validate customer existence (called by Order Service)

**Data Model:**
```json
{
  "id": 1,
  "name": "string",
  "email": "string",
  "phone": "string",
  "created_at": "datetime"
}
```

**Storage:** In-memory (dictionary)

**Key Endpoints:**
- `GET /customers` - List all customers
- `GET /customers/{id}` - Get specific customer
- `POST /customers` - Create new customer
- `PUT /customers/{id}` - Update customer
- `DELETE /customers/{id}` - Delete customer

---

### 3. Restaurant Service (Port 5002)

**Role:** Provider Service

**Responsibilities:**
- Manage restaurant data
- CRUD operations on restaurants
- Validate restaurant existence (called by Order Service)

**Data Model:**
```json
{
  "id": 1,
  "name": "string",
  "location": "string",
  "cuisine": "string",
  "created_at": "datetime"
}
```

**Storage:** In-memory (dictionary)

**Default Data:**
- Restaurant 1: "Pastry" - Jakarta, Indonesia

**Key Endpoints:**
- `GET /restaurants` - List all restaurants
- `GET /restaurants/{id}` - Get specific restaurant
- `POST /restaurants` - Create new restaurant
- `PUT /restaurants/{id}` - Update restaurant
- `DELETE /restaurants/{id}` - Delete restaurant

---

### 4. Menu Service (Port 5003)

**Role:** Provider Service

**Responsibilities:**
- Manage menu items
- CRUD operations on menus
- Validate menu items and return pricing (called by Order Service)

**Data Model:**
```json
{
  "id": 1,
  "restaurant_id": 1,
  "name": "string",
  "price": 35000,
  "description": "string",
  "created_at": "datetime"
}
```

**Storage:** In-memory (dictionary)

**Default Menu Items (Restaurant 1):**
| ID | Name | Price |
|----|------|-------|
| 1 | Chocolate Croissant | 35,000 |
| 2 | Strawberry Tart | 45,000 |
| 3 | Vanilla Donut | 25,000 |
| 4 | Matcha Cake | 55,000 |

**Key Endpoints:**
- `GET /menus` - List all menu items
- `GET /menus/{id}` - Get specific menu item
- `GET /menus/restaurant/{id}` - Get menus for restaurant
- `POST /menus` - Create new menu item
- `PUT /menus/{id}` - Update menu item
- `DELETE /menus/{id}` - Delete menu item

---

### 5. Order Service (Port 5004)

**Role:** Consumer Service (Orchestrates Other Services)

**Responsibilities:**
- Manage orders
- CRUD operations on orders
- Validate orders using other services (Service-to-Service Communication)
- Aggregate data from multiple services

**Data Model:**
```json
{
  "id": 1,
  "customer_id": 1,
  "restaurant_id": 1,
  "customer_name": "string",
  "restaurant_name": "string",
  "items": [
    {
      "menu_id": 1,
      "name": "string",
      "quantity": 2,
      "price": 35000
    }
  ],
  "total_price": 115000,
  "status": "pending",
  "delivery_address": "string",
  "payment_method": "cash",
  "created_at": "datetime"
}
```

**Service Integration Flow:**

When creating an order:

```
1. Client sends order request to API Gateway
                ↓
2. API Gateway routes to Order Service
                ↓
3. Order Service validates customer
   └─ Calls Customer Service: GET /customers/{customer_id}
   └─ If fails → Return 404 error
                ↓
4. Order Service validates restaurant
   └─ Calls Restaurant Service: GET /restaurants/{restaurant_id}
   └─ If fails → Return 404 error
                ↓
5. Order Service validates each menu item
   └─ For each item → Calls Menu Service: GET /menus/{menu_id}
   └─ Gets menu item name and price
   └─ Calculates item total (price × quantity)
   └─ Accumulates total order price
   └─ If any fails → Return 404 error
                ↓
6. Order Service aggregates data
   └─ Adds customer_name from Customer Service
   └─ Adds restaurant_name from Restaurant Service
   └─ Adds menu names from Menu Service
                ↓
7. Order Service creates order with validated data
                ↓
8. Returns complete order with all details
```

**Storage:** In-memory (dictionary)

**Key Endpoints:**
- `GET /orders` - List all orders
- `GET /orders/{id}` - Get specific order
- `GET /orders/customer/{id}` - Get customer's orders
- `POST /orders` - Create order (with validation)
- `PUT /orders/{id}` - Update order status
- `DELETE /orders/{id}` - Cancel order

---

## Communication Patterns

### 1. Client-to-Gateway Communication

```
Client (Browser)
    │
    └─ HTTP Request (JSON)
       Authorization: Bearer {JWT_TOKEN}
    │
    ↓
API Gateway
    │
    └─ Validates token
    └─ Routes request
    └─ HTTP Response (JSON)
    │
    ↑
Client (Browser)
```

### 2. Gateway-to-Service Communication

```
API Gateway
    │
    └─ HTTP Request (JSON)
    │
    ↓
Microservice (Customer/Restaurant/Menu/Order)
    │
    └─ Processes request
    └─ HTTP Response (JSON)
    │
    ↑
API Gateway
```

### 3. Service-to-Service Communication (Order Service)

```
Order Service
    │
    ├─ HTTP GET Request to Customer Service
    │  └─ /customers/{customer_id}
    │
    ├─ HTTP GET Request to Restaurant Service
    │  └─ /restaurants/{restaurant_id}
    │
    ├─ HTTP GET Request to Menu Service (multiple)
    │  └─ /menus/{menu_id}
    │
    └─ Validates all responses
    └─ Aggregates data
    └─ Creates order
```

---

## Authentication Flow

### JWT Token Flow

```
1. Login Request
   POST /api/auth/login
   {
     "username": "admin",
     "password": "password"
   }
                ↓
2. API Gateway validates credentials
                ↓
3. Generates JWT Token
   Header: {"typ":"JWT","alg":"HS256"}
   Payload: {"identity":"admin"}
   Signature: HMACSHA256(secret)
                ↓
4. Returns token to client
   {
     "token": "eyJ0eXAi..."
   }
                ↓
5. Client stores token (localStorage)
                ↓
6. For authenticated requests:
   Authorization: Bearer {token}
                ↓
7. API Gateway verifies token
   - Checks signature
   - Checks expiration
   - Extracts identity
                ↓
8. Routes request to service if valid
   - Rejects if invalid/expired
```

---

## Error Handling Strategy

### Error Response Format

```json
{
  "success": false,
  "message": "Error description"
}
```

### HTTP Status Codes

| Code | Scenario | Example |
|------|----------|---------|
| 200 | Successful GET/PUT/DELETE | Order updated |
| 201 | Successful POST (created) | Order created |
| 400 | Bad request data | Missing fields |
| 401 | Authentication failed | Invalid token |
| 404 | Resource not found | Customer ID not found |
| 500 | Server error | Database error |

### Validation Error Examples

**Missing Required Fields:**
```json
{
  "success": false,
  "message": "Missing required fields: customer_id, restaurant_id, items"
}
```

**Resource Not Found:**
```json
{
  "success": false,
  "message": "Customer 999 not found"
}
```

**Invalid Authentication:**
```json
{
  "success": false,
  "message": "Invalid credentials"
}
```

---

## Data Flow Example: Order Creation

### Request Flow

```
┌─ Frontend (index.html)
│  - User fills order form
│  - Submits order data
│
└─ API Gateway (port 5000)
   └─ /api/orders [POST]
   └─ Validates JWT token
   └─ Routes to Order Service (port 5004)
   │
   └─ Order Service
      │
      ├─ Validates customer
      │  └─ HTTP GET to Customer Service (port 5001)
      │  └─ /customers/{customer_id}
      │
      ├─ Validates restaurant
      │  └─ HTTP GET to Restaurant Service (port 5002)
      │  └─ /restaurants/{restaurant_id}
      │
      ├─ Validates each menu item
      │  └─ HTTP GET to Menu Service (port 5003)
      │  └─ /menus/{menu_id} (repeated for each item)
      │
      ├─ Aggregates data
      │  └─ Adds customer_name
      │  └─ Adds restaurant_name
      │  └─ Adds menu names and prices
      │  └─ Calculates total price
      │
      └─ Creates order
         └─ Stores in memory database
         └─ Returns order object with ID
         │
         └─ API Gateway routes response back
            │
            └─ Frontend receives response
               └─ Shows success message
               └─ Updates order history
```

### Response Format

```json
{
  "success": true,
  "message": "Order created successfully",
  "data": {
    "id": 2,
    "customer_id": 1,
    "restaurant_id": 1,
    "customer_name": "John Doe",        ← From Customer Service
    "restaurant_name": "Pastry",        ← From Restaurant Service
    "items": [
      {
        "menu_id": 1,
        "name": "Chocolate Croissant",  ← From Menu Service
        "quantity": 2,
        "price": 35000                  ← From Menu Service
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

---

## Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Backend Framework | Flask | 3.0.0 |
| Authentication | Flask-JWT-Extended | 4.5.3 |
| CORS | Flask-CORS | 4.0.0 |
| HTTP Client | requests | 2.31.0 |
| Config | python-dotenv | 1.0.0 |
| Language | Python | 3.8+ |

---

## Scalability & Future Improvements

### Current Limitations (Development)
- In-memory storage (data lost on restart)
- No database persistence
- Single instance per service
- No load balancing
- No rate limiting
- No caching

### Future Enhancements
1. **Database Layer**
   - SQLAlchemy with PostgreSQL/MySQL
   - Persistent data storage
   - Transaction support

2. **Service Registry**
   - Service discovery
   - Health checks
   - Load balancing

3. **Caching**
   - Redis for caching frequent requests
   - Reduced latency

4. **Message Queue**
   - RabbitMQ/Kafka for async operations
   - Decoupled service communication
   - Retry mechanisms

5. **Monitoring & Logging**
   - Centralized logging (ELK stack)
   - Service monitoring
   - Performance metrics

6. **Containerization**
   - Docker containers
   - Docker Compose orchestration
   - Kubernetes deployment

7. **Security**
   - OAuth 2.0/OpenID Connect
   - Role-based access control (RBAC)
   - API rate limiting
   - Request signing

8. **API Enhancement**
   - GraphQL support
   - Pagination
   - Filtering & sorting
   - API versioning

---

## Design Patterns Used

### 1. **Microservices Pattern**
- Independent services with single responsibility
- Loosely coupled, highly cohesive
- Service independence

### 2. **API Gateway Pattern**
- Single entry point for all requests
- Centralized authentication
- Simplified client interaction

### 3. **Service-to-Service Communication Pattern**
- Synchronous HTTP calls
- Request/response based
- Order Service as consumer

### 4. **Provider/Consumer Pattern**
- Customer, Restaurant, Menu as providers
- Order Service as consumer
- Clear separation of concerns

### 5. **JWT Authentication Pattern**
- Token-based authentication
- Stateless verification
- Scalable authentication

### 6. **Aggregation Pattern**
- Order Service aggregates data from multiple services
- Combines information from different sources

---

## Key Architectural Decisions

### ✅ Why Microservices?
- Demonstrates service integration concepts
- Independent scaling potential
- Clear separation of concerns
- Easy to test individual services

### ✅ Why API Gateway?
- Single entry point for clients
- Centralized authentication
- Service abstraction
- Simplified client logic

### ✅ Why JWT Authentication?
- Stateless authentication
- Scalable across services
- Self-contained token
- Industry standard

### ✅ Why REST API?
- Standard HTTP methods
- Easy to understand
- Widely supported
- Simple to test

### ✅ Why In-Memory Storage?
- Fast development
- Easy testing
- Simplified setup (no database required)
- Good for learning/demonstration

---

## Conclusion

This architecture demonstrates a modern microservices approach with:
- Clear service boundaries
- Independent services
- Centralized authentication
- Service-to-service communication
- Standard REST API patterns

The system is designed for educational purposes while following industry best practices that can be extended to production-level applications.

---
