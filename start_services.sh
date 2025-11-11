#!/bin/bash

# Pastry Delivery - Start All Services Script
# This script starts all microservices in separate terminal windows

echo "🥐 Starting Pastry Delivery Services..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+"
    exit 1
fi

# Check if required packages are installed
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Dependencies not installed. Running: pip install -r backend/requirements.txt"
    pip install -r backend/requirements.txt
fi

echo "Starting services..."
echo ""

# Function to start a service
start_service() {
    local service_name=$1
    local service_path=$2
    local port=$3
    
    echo "📍 Starting $service_name (Port $port)..."
    
    # For macOS, use 'open' command to open new terminal
    if [[ "$OSTYPE" == "darwin"* ]]; then
        osascript <<EOF
tell app "Terminal"
    do script "cd '$service_path' && python app.py"
end tell
EOF
    else
        # For Linux, try to open new gnome-terminal or xterm
        if command -v gnome-terminal &> /dev/null; then
            gnome-terminal -- bash -c "cd '$service_path' && python app.py; bash"
        elif command -v xterm &> /dev/null; then
            xterm -e "cd '$service_path' && python app.py" &
        else
            echo "⚠️  Could not open new terminal. Starting in background..."
            cd "$service_path" && python app.py &
        fi
    fi
}

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Start API Gateway
start_service "API Gateway" "$SCRIPT_DIR/backend/api_gateway" 5000
sleep 1

# Start Customer Service
start_service "Customer Service" "$SCRIPT_DIR/backend/services/customer_service" 5001
sleep 1

# Start Restaurant Service
start_service "Restaurant Service" "$SCRIPT_DIR/backend/services/restaurant_service" 5002
sleep 1

# Start Menu Service
start_service "Menu Service" "$SCRIPT_DIR/backend/services/menu_service" 5003
sleep 1

# Start Order Service
start_service "Order Service" "$SCRIPT_DIR/backend/services/order_service" 5004
sleep 1

echo ""
echo "✅ All services have been started!"
echo ""
echo "Service URLs:"
echo "  • API Gateway: http://localhost:5000"
echo "  • Customer Service: http://localhost:5001"
echo "  • Restaurant Service: http://localhost:5002"
echo "  • Menu Service: http://localhost:5003"
echo "  • Order Service: http://localhost:5004"
echo ""
echo "Frontend:"
echo "  cd frontend"
echo "  python3 -m http.server 8000"
echo "  Visit http://localhost:8000"
echo ""
echo "Stop services: Close the terminal windows"
echo ""
