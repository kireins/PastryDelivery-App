# 🥐 Pastry Delivery App - Complete Project Documentation

Welcome to the Pastry Delivery Food Delivery System! This is a complete microservices-based application demonstrating REST API design, service integration, and JWT authentication.

---

## 📁 Project Structure

```
PastryDelivery-App/
│
├── backend/
│   ├── api_gateway/
│   │   └── app.py                  # API Gateway with JWT auth (Port 5000)
│   │
│   ├── services/
│   │   ├── customer_service/
│   │   │   └── app.py              # Customer Service (Port 5001)
│   │   ├── restaurant_service/
│   │   │   └── app.py              # Restaurant Service (Port 5002)
│   │   ├── menu_service/
│   │   │   └── app.py              # Menu Service (Port 5003)
│   │   └── order_service/
│   │       └── app.py              # Order Service (Port 5004)
│   │
│   ├── requirements.txt             # Python dependencies
│   └── .env                        # Environment configuration
│
├── frontend/
│   └── index.html                  # Web UI (HTML/CSS/JavaScript)
│
├── documentation/
│   ├── Pastry_Delivery_API.postman_collection.json  # Postman collection
│   ├── README.md                   # Main documentation
│   ├── QUICK_START.md              # Quick start guide
│   ├── API_SPECIFICATION.md        # Detailed API specs
│   ├── TESTING_GUIDE.md            # Testing instructions
│   ├── ARCHITECTURE.md             # System design
│   └── PROJECT_OVERVIEW.md         # This file
│
└── .env                           # Root environment file
```

---

## 🚀 Quick Links

### Getting Started
- **[QUICK_START.md](./QUICK_START.md)** - Start here! Step-by-step setup instructions
- **[README.md](./README.md)** - Complete project documentation

### Documentation
- **[API_SPECIFICATION.md](./API_SPECIFICATION.md)** - All API endpoints and request/response formats
- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - System design, microservices, and communication patterns
- **[TESTING_GUIDE.md](./TESTING_GUIDE.md)** - Comprehensive testing scenarios and examples

### API Testing
- **[Pastry_Delivery_API.postman_collection.json](./Pastry_Delivery_API.postman_collection.json)** - Import into Postman

---

## 🏗️ Architecture at a Glance

```
Frontend (HTML/CSS) → API Gateway (Port 5000)
                          ↓
         ┌────────────────┼────────────────┐
         ↓                ↓                ↓
   Customer Service  Restaurant Service  Menu Service
   (Port 5001)       (Port 5002)         (Port 5003)
   PROVIDER          PROVIDER            PROVIDER
                          ↓
                    Order Service
                    (Port 5004)
                    CONSUMER
```

---

## ✨ Key Features

### ✅ Backend
- **4 Microservices**: Customer, Restaurant, Menu, Order
- **API Gateway**: Centralized routing with JWT authentication
- **Service Integration**: Order Service validates data from other services
- **REST API**: Standard HTTP methods with JSON payloads
- **Error Handling**: Comprehensive error responses
- **In-Memory Database**: Fast development and testing

### ✅ Frontend
- **Modern UI**: Responsive design with custom color palette
- **Real-time Ordering**: Place orders with instant validation
- **JWT Integration**: Login and token-based authentication
- **Order History**: View all placed orders
- **Menu Display**: Beautiful product showcase

### ✅ Documentation
- **Complete API Docs**: Every endpoint documented with examples
- **Postman Collection**: Ready-to-use API testing collection
- **Architecture Guide**: Detailed system design explanations
- **Testing Guide**: Step-by-step testing procedures
- **Quick Start**: Installation and setup instructions

---

## 🔐 Authentication

### Default Credentials
```
Username: admin
Password: password
```

### JWT Token
- **Issued by**: API Gateway on `/api/auth/login`
- **Valid for**: 24 hours
- **Format**: Bearer token in Authorization header
- **Algorithm**: HS256 (HMAC SHA256)

---

## 📊 Default Data

### Restaurant
- **Name**: Pastry
- **Location**: Jakarta, Indonesia

### Menu Items
| Name | Price |
|------|-------|
| Chocolate Croissant | Rp 35,000 |
| Strawberry Tart | Rp 45,000 |
| Vanilla Donut | Rp 25,000 |
| Matcha Cake | Rp 55,000 |

### Customers (Pre-loaded)
- **John Doe**: john@example.com, 081234567890
- **Jane Smith**: jane@example.com, 082345678901

---

## 🔧 Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| Backend Framework | Flask | 3.0.0 |
| Authentication | Flask-JWT-Extended | 4.5.3 |
| CORS Support | Flask-CORS | 4.0.0 |
| HTTP Requests | requests | 2.31.0 |
| Config Management | python-dotenv | 1.0.0 |
| Language | Python | 3.8+ |
| Frontend | HTML/CSS/JavaScript | - |

---

## 📦 Installation

### Prerequisites
```bash
python3 --version  # 3.8+
pip --version
```

### Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

---

## 🎯 Running the Application

### Terminal 1 - API Gateway
```bash
cd backend/api_gateway
python app.py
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

### Access Frontend
```bash
cd frontend
python3 -m http.server 8000
# Visit http://localhost:8000
```

---

## 📡 API Endpoints Summary

### Authentication
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/auth/login` | Get JWT token |
| GET | `/api/auth/verify` | Verify token |

### Customers
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/customers` | List all customers |
| GET | `/api/customers/{id}` | Get customer by ID |
| POST | `/api/customers` | Create customer |
| PUT | `/api/customers/{id}` | Update customer |
| DELETE | `/api/customers/{id}` | Delete customer |

### Restaurants
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/restaurants` | List all restaurants |
| GET | `/api/restaurants/{id}` | Get restaurant by ID |
| POST | `/api/restaurants` | Create restaurant |
| PUT | `/api/restaurants/{id}` | Update restaurant |
| DELETE | `/api/restaurants/{id}` | Delete restaurant |

### Menus
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/menus` | List all menus |
| GET | `/api/menus/{id}` | Get menu by ID |
| GET | `/api/menus/restaurant/{id}` | Get restaurant menus |
| POST | `/api/menus` | Create menu item |
| PUT | `/api/menus/{id}` | Update menu item |
| DELETE | `/api/menus/{id}` | Delete menu item |

### Orders
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/orders` | List all orders |
| GET | `/api/orders/{id}` | Get order by ID |
| GET | `/api/orders/customer/{id}` | Get customer orders |
| POST | `/api/orders` | Create order ⭐ |
| PUT | `/api/orders/{id}` | Update order |
| DELETE | `/api/orders/{id}` | Cancel order |

**⭐ Create Order**: Special consumer endpoint that validates customer, restaurant, and menu items from other services

---

## 🧪 Testing

### Quick Test (API)
```bash
# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'

# Get menu
TOKEN="your_token"
curl -X GET http://localhost:5000/api/menus \
  -H "Authorization: Bearer $TOKEN"
```

### Postman Testing
1. Open Postman
2. Import `documentation/Pastry_Delivery_API.postman_collection.json`
3. Set `baseUrl` variable to `http://localhost:5000/api`
4. Use requests to test all endpoints

### Frontend Testing
1. Click Login button
2. Add items to cart
3. Fill delivery details
4. Place order
5. View order history

See [TESTING_GUIDE.md](./TESTING_GUIDE.md) for detailed test scenarios.

---

## 📚 Learning Resources

### Understanding Microservices
- **4 Independent Services**: Each has single responsibility
- **Provider Pattern**: Customer, Restaurant, Menu services provide data
- **Consumer Pattern**: Order service consumes data from others
- **Service-to-Service Communication**: Order Service calls other services via HTTP

### Understanding REST API
- Standard HTTP methods (GET, POST, PUT, DELETE)
- JSON request/response format
- HTTP status codes for results
- Resource-based URL design

### Understanding JWT
- Token-based stateless authentication
- Three parts: Header.Payload.Signature
- Verified using secret key
- Includes identity and expiration

---

## 🔍 Key Architectural Concepts Demonstrated

### 1. Microservices Architecture
```
Each service:
✓ Independent deployment
✓ Own database (in-memory)
✓ Specific business logic
✓ Clear API contract
```

### 2. API Gateway Pattern
```
Gateway handles:
✓ Authentication
✓ Request routing
✓ Response aggregation
✓ Error handling
```

### 3. Service Integration
```
Order Service (Consumer):
├─ Validates customer exists
├─ Validates restaurant exists
├─ Validates menu items exist
└─ Aggregates data from all services
```

### 4. Authentication & Security
```
JWT Flow:
Login → Token → Store → Send in requests → Validate
```

---

## ⚙️ Configuration

### Environment Variables (.env)
```
JWT_SECRET_KEY=your_secret_key_pastry_delivery_2025
JWT_ALGORITHM=HS256
CUSTOMER_SERVICE_URL=http://localhost:5001
RESTAURANT_SERVICE_URL=http://localhost:5002
MENU_SERVICE_URL=http://localhost:5003
ORDER_SERVICE_URL=http://localhost:5004
```

### Port Configuration
| Service | Port |
|---------|------|
| API Gateway | 5000 |
| Customer Service | 5001 |
| Restaurant Service | 5002 |
| Menu Service | 5003 |
| Order Service | 5004 |
| Frontend | 8000 |

---

## 🐛 Troubleshooting

### Issue: Services won't start
**Solution**: Check if ports are available or change port numbers

### Issue: CORS errors in frontend
**Solution**: Flask-CORS is enabled, ensure API Gateway is running

### Issue: Order creation fails
**Solution**: Verify customer_id, restaurant_id, and menu_ids exist

### Issue: Token expired
**Solution**: Login again to get new token

See [README.md](./README.md) for more troubleshooting tips.

---

## 📝 Project Summary

This Pastry Delivery system implements:

✅ **Microservices Architecture** - 4 independent services with clear roles  
✅ **API Gateway** - Centralized authentication and routing  
✅ **Service Integration** - Order Service validates data from other services  
✅ **JWT Authentication** - Secure token-based access  
✅ **REST API** - Standard HTTP-based communication  
✅ **Frontend Integration** - Web UI consuming the API  
✅ **Complete Documentation** - API specs, architecture, and testing guides  
✅ **Postman Collection** - Ready-to-use API testing  

---

## 📖 Documentation Files

| File | Purpose |
|------|---------|
| **README.md** | Main documentation with overview and setup |
| **QUICK_START.md** | Quick installation and running guide |
| **API_SPECIFICATION.md** | Detailed API endpoint documentation |
| **ARCHITECTURE.md** | System design and architectural patterns |
| **TESTING_GUIDE.md** | Testing procedures and examples |
| **PROJECT_OVERVIEW.md** | This file - index of all documentation |

---

## 🎓 Educational Value

This project teaches:

1. **Microservices Concepts**
   - Service independence
   - Clear responsibilities
   - Loose coupling

2. **API Design**
   - RESTful principles
   - HTTP methods
   - Status codes
   - Error handling

3. **Authentication & Security**
   - JWT tokens
   - Bearer authentication
   - Token validation

4. **Service Communication**
   - Synchronous HTTP calls
   - Request/response patterns
   - Data aggregation

5. **Web Development**
   - Frontend/Backend interaction
   - API integration
   - Modern JavaScript

---

## 📞 Support

For issues or questions:
1. Check the relevant documentation file
2. Review the Testing Guide for examples
3. Check service logs for detailed error messages
4. Verify all services are running on correct ports

---

## 📄 License

MIT License - Free to use and modify for educational purposes

---

## 🎉 Getting Started

👉 **Start here**: [QUICK_START.md](./QUICK_START.md)

Then explore:
- [API_SPECIFICATION.md](./API_SPECIFICATION.md) - Learn all endpoints
- [TESTING_GUIDE.md](./TESTING_GUIDE.md) - Test the system
- [ARCHITECTURE.md](./ARCHITECTURE.md) - Understand the design

---

**Made with ❤️ for learning modern microservices architecture**

*Last Updated: November 11, 2024*
