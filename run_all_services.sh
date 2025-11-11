#!/bin/bash

# Pastry Delivery - All Services Launcher
# This script starts all 5 microservices in the correct order

BASE_DIR="/Users/luckygirlsyndrome/Documents/College/IAE-PROJECTS/PastryDelivery-App"
cd "$BASE_DIR"

# Activate virtual environment
source venv/bin/activate

echo "🚀 Starting Pastry Delivery Microservices..."
echo ""

# Kill any existing processes on our ports
echo "🧹 Cleaning up old processes..."
for port in 5001 5002 5003 5004 5005; do
    lsof -i :$port 2>/dev/null | grep LISTEN | awk '{print $2}' | xargs kill -9 2>/dev/null
done
sleep 1
echo "✓ Ports cleared"
echo ""

# Start each service in the background
echo "📦 Starting services..."

# Customer Service (5001)
echo "  → Customer Service (port 5001)..."
cd "$BASE_DIR/backend/services/customer_service"
python app.py > /tmp/customer_service.log 2>&1 &
sleep 1

# Restaurant Service (5002)
echo "  → Restaurant Service (port 5002)..."
cd "$BASE_DIR/backend/services/restaurant_service"
python app.py > /tmp/restaurant_service.log 2>&1 &
sleep 1

# Menu Service (5003)
echo "  → Menu Service (port 5003)..."
cd "$BASE_DIR/backend/services/menu_service"
python app.py > /tmp/menu_service.log 2>&1 &
sleep 1

# Order Service (5004)
echo "  → Order Service (port 5004)..."
cd "$BASE_DIR/backend/services/order_service"
python app.py > /tmp/order_service.log 2>&1 &
sleep 1

# API Gateway (5005)
echo "  → API Gateway (port 5005)..."
cd "$BASE_DIR/backend/api_gateway"
python app.py > /tmp/api_gateway.log 2>&1 &
sleep 2

cd "$BASE_DIR"

echo ""
echo "✅ All services started!"
echo ""
echo "📋 Service Status:"
lsof -i :5001,:5002,:5003,:5004,:5005 2>/dev/null | grep LISTEN | awk '{print "  ✓", $9, "(" $1 ")"}'

echo ""
echo "🌐 API Gateway: http://localhost:5005"
echo "📖 Frontend: http://localhost:8000"
echo ""
echo "📝 Logs available at:"
echo "  /tmp/customer_service.log"
echo "  /tmp/restaurant_service.log"
echo "  /tmp/menu_service.log"
echo "  /tmp/order_service.log"
echo "  /tmp/api_gateway.log"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Keep script running to maintain background processes
wait
