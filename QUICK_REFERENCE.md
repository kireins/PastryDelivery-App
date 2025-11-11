# 🥐 Pastry Delivery - Quick Reference Card

## 🚀 Start Here (Choose Your Path)

### I want to RUN the app (5 minutes)
```bash
cd backend
pip install -r requirements.txt

# Then choose ONE:
./start_services.sh        # macOS/Linux
# OR
start_services.bat         # Windows

# Then open:
# http://localhost:8000 (after: cd frontend && python3 -m http.server 8000)
```
📖 Read: **QUICK_START.md**

---

### I want to TEST the API (10 minutes)
1. Follow "Run the app" above
2. Import `documentation/Pastry_Delivery_API.postman_collection.json` into Postman
3. Login to get token
4. Use provided requests to test endpoints

📖 Read: **TESTING_GUIDE.md**

---

### I want to UNDERSTAND the architecture (20 minutes)
📖 Read: **ARCHITECTURE.md**

Then study the service files:
- `backend/api_gateway/app.py` - Central router
- `backend/services/order_service/app.py` - Consumer service

---

### I want ALL the details (Complete overview)
📖 Read: **README.md** then explore:
- **API_SPECIFICATION.md** - Every endpoint
- **ARCHITECTURE.md** - System design
- **TESTING_GUIDE.md** - How to test

---

## 📍 Key Port Numbers

```
API Gateway        → 5005
Customer Service   → 5001
Restaurant Service → 5002
Menu Service       → 5003
Order Service      → 5004
Frontend           → 8000
```

---

## 🔑 Default Credentials

```
Username: admin
Password: password
```

---

## 📊 Default Data

**Restaurant**: Pastry (Jakarta)

**Menu Items**:
1. Chocolate Croissant - Rp 35,000
2. Strawberry Tart - Rp 45,000
3. Vanilla Donut - Rp 25,000
4. Matcha Cake - Rp 55,000

**Customers**:
- John Doe (john@example.com)
- Jane Smith (jane@example.com)

---

## 📚 Documentation Files

| File | Time | Purpose |
|------|------|---------|
| QUICK_START.md | 5 min | Fast setup |
| README.md | 10 min | Full overview |
| API_SPECIFICATION.md | 15 min | All endpoints |
| ARCHITECTURE.md | 20 min | System design |
| TESTING_GUIDE.md | 15 min | How to test |
| PROJECT_OVERVIEW.md | 10 min | Docs index |
| FILE_MANIFEST.md | 5 min | File listing |
| COMPLETION_CHECKLIST.md | 10 min | What's done |
| IMPLEMENTATION_SUMMARY.md | 10 min | Features |
| FINAL_SUMMARY.md | 10 min | Executive summary |

---

## 🔐 Authentication Flow

```
1. POST /api/auth/login
   {"username": "admin", "password": "password"}
   
2. Get token from response
   
3. Use in requests:
   Authorization: Bearer {token}
```

---

## 📡 API Endpoints (Quick Reference)

### Authentication (2)
- POST `/api/auth/login` - Get token
- GET `/api/auth/verify` - Check token

### Customers (5)
- GET `/api/customers` - All
- GET `/api/customers/{id}` - One
- POST `/api/customers` - Create
- PUT `/api/customers/{id}` - Update
- DELETE `/api/customers/{id}` - Delete

### Restaurants (5)
- GET `/api/restaurants` - All
- GET `/api/restaurants/{id}` - One
- POST `/api/restaurants` - Create
- PUT `/api/restaurants/{id}` - Update
- DELETE `/api/restaurants/{id}` - Delete

### Menus (6)
- GET `/api/menus` - All
- GET `/api/menus/{id}` - One
- GET `/api/menus/restaurant/{id}` - By restaurant
- POST `/api/menus` - Create
- PUT `/api/menus/{id}` - Update
- DELETE `/api/menus/{id}` - Delete

### Orders (6)
- GET `/api/orders` - All
- GET `/api/orders/{id}` - One
- GET `/api/orders/customer/{id}` - By customer
- POST `/api/orders` - Create ⭐ (validates other services)
- PUT `/api/orders/{id}` - Update
- DELETE `/api/orders/{id}` - Cancel

---

## 🧪 Quick Test Example

```bash
# 1. Login
curl -X POST http://localhost:5005/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'

# 2. Save token from response

# 3. Test an endpoint
TOKEN="your_token_here"
curl -X GET http://localhost:5005/api/menus \
  -H "Authorization: Bearer $TOKEN"

# 4. Create an order
curl -X POST http://localhost:5005/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "customer_id": 1,
    "restaurant_id": 1,
    "items": [{"menu_id": 1, "quantity": 2}],
    "delivery_address": "Jl. Test",
    "payment_method": "cash"
  }'
```

---

## 🎯 Service Integration (Key Feature)

When you **POST /api/orders**, this happens:

1. Order Service validates **customer exists** (calls Customer Service)
2. Order Service validates **restaurant exists** (calls Restaurant Service)
3. Order Service validates **menu items exist** (calls Menu Service for each)
4. All data validated → **order is created**
5. Response includes data from **all services** (aggregated)

This demonstrates **microservices communication**!

---

## 🔧 Troubleshooting Quick Fixes

### "Port already in use"
```bash
# macOS/Linux
lsof -i :5005
kill -9 <PID>

# Windows
netstat -ano | findstr :5005
taskkill /PID <PID> /F
```

### "Module not found"
```bash
cd backend
pip install -r requirements.txt
```

### "CORS error"
- Ensure API Gateway is running on port 5000
- Check Flask-CORS is imported

### "Token expired"
- Login again to get new token
- Token lasts 24 hours

### "Order creation fails"
- Verify customer_id exists
- Verify restaurant_id exists
- Verify menu_ids exist

---

## 📁 File Structure at a Glance

```
PastryDelivery-App/
├── README.md                              ← START HERE
├── QUICK_START.md                         ← For fast setup
├── backend/
│   ├── api_gateway/app.py                (Port 5000)
│   └── services/
│       ├── customer_service/app.py       (Port 5001)
│       ├── restaurant_service/app.py     (Port 5002)
│       ├── menu_service/app.py           (Port 5003)
│       └── order_service/app.py          (Port 5004)
├── frontend/
│   └── index.html                        (User interface)
└── documentation/
    ├── API_SPECIFICATION.md              (Endpoints)
    ├── ARCHITECTURE.md                   (Design)
    ├── TESTING_GUIDE.md                  (Tests)
    └── Pastry_Delivery_API.postman_collection.json
```

---

## ⚡ Command Cheat Sheet

### Start Services
```bash
# Option 1: Auto-start (recommended)
./start_services.sh          # macOS/Linux
start_services.bat           # Windows

# Option 2: Manual
cd backend/api_gateway && python app.py           # Terminal 1
cd backend/services/customer_service && python app.py    # Terminal 2
cd backend/services/restaurant_service && python app.py  # Terminal 3
cd backend/services/menu_service && python app.py        # Terminal 4
cd backend/services/order_service && python app.py       # Terminal 5
```

### Start Frontend
```bash
cd frontend
python3 -m http.server 8000
# Visit http://localhost:8000
```

### Test API
```bash
# Get token
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'

# Test endpoint with token
curl -X GET http://localhost:5000/api/menus \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## 🎓 Learning Path

**Beginner**
1. Run the app (QUICK_START.md)
2. Use the frontend
3. Place an order

**Intermediate**
1. Import Postman collection
2. Test all endpoints
3. Read API_SPECIFICATION.md

**Advanced**
1. Read ARCHITECTURE.md
2. Study service code
3. Understand integration patterns
4. Extend with new features

---

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] All 5 services starting without errors
- [ ] Frontend loads on http://localhost:8000
- [ ] Can login (admin/password)
- [ ] Can view menu items
- [ ] Can place order
- [ ] Order shows in history
- [ ] Postman collection imports successfully

---

## 🚀 Next Steps

1. **Read QUICK_START.md** (5 minutes)
2. **Run the services** (2 minutes)
3. **Test with frontend** (5 minutes)
4. **Import Postman collection** (2 minutes)
5. **Read ARCHITECTURE.md** (20 minutes)
6. **Explore the code** (30 minutes)

---

## 📞 Need Help?

| Problem | Solution |
|---------|----------|
| Can't start services | Check Python version, install dependencies |
| API errors | Verify all services are running, check ports |
| Frontend errors | Ensure API Gateway is on port 5000 |
| Auth errors | Login again, token expires after 24h |
| Test failures | Follow TESTING_GUIDE.md |

---

## 💡 Key Concepts

- **Microservices**: 5 independent services
- **API Gateway**: Central routing & auth
- **JWT**: Token-based security
- **REST**: Standard HTTP API design
- **Integration**: Order Service calls other services

---

## 🎉 Ready to Go!

Everything is installed and documented.

**Pick a starting point above and begin!**

---

**Questions?** Check the relevant documentation file above.

**Good luck! 🚀🥐**
