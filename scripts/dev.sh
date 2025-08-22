#!/bin/bash

# SkyMail AI Development Script
# This script starts both frontend and backend services for local development

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if required tools are installed
check_dependencies() {
    print_status "Checking dependencies..."
    
    # Check Node.js
    if ! command -v node &> /dev/null; then
        print_error "Node.js is not installed. Please install Node.js 18+"
        exit 1
    fi
    
    # Check npm
    if ! command -v npm &> /dev/null; then
        print_error "npm is not installed. Please install npm"
        exit 1
    fi
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3.9+"
        exit 1
    fi
    
    # Check pip
    if ! command -v pip3 &> /dev/null; then
        print_error "pip3 is not installed. Please install pip3"
        exit 1
    fi
    
    print_success "All dependencies are installed"
}

# Install frontend dependencies
install_frontend() {
    print_status "Installing frontend dependencies..."
    cd frontend
    
    if [ ! -d "node_modules" ]; then
        npm install
        print_success "Frontend dependencies installed"
    else
        print_status "Frontend dependencies already installed"
    fi
    
    cd ..
}

# Install backend dependencies
install_backend() {
    print_status "Installing backend dependencies..."
    cd backend
    
    if [ ! -d "venv" ]; then
        print_status "Creating Python virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Install dependencies
    pip install -r requirements.txt
    
    print_success "Backend dependencies installed"
    cd ..
}

# Check environment files
check_env_files() {
    print_status "Checking environment files..."
    
    # Check frontend env
    if [ ! -f "frontend/.env.local" ]; then
        print_warning "frontend/.env.local not found. Creating from example..."
        cp frontend/env.example frontend/.env.local
        print_success "Created frontend/.env.local"
    fi
    
    # Check backend env
    if [ ! -f "backend/.env" ]; then
        print_warning "backend/.env not found. Creating from example..."
        cp backend/env.example backend/.env
        print_success "Created backend/.env"
    fi
}

# Start services
start_services() {
    print_status "Starting SkyMail AI services..."
    
    # Function to handle cleanup on exit
    cleanup() {
        print_status "Shutting down services..."
        kill $FRONTEND_PID $BACKEND_PID 2>/dev/null || true
        exit 0
    }
    
    # Set up signal handlers
    trap cleanup SIGINT SIGTERM
    
    # Start backend
    print_status "Starting backend server..."
    cd backend
    source venv/bin/activate
    uvicorn main:app --reload --host 0.0.0.0 --port 8000 &
    BACKEND_PID=$!
    cd ..
    
    # Wait a moment for backend to start
    sleep 3
    
    # Start frontend
    print_status "Starting frontend server..."
    cd frontend
    npm run dev &
    FRONTEND_PID=$!
    cd ..
    
    print_success "Services started successfully!"
    print_status "Frontend: http://localhost:3000"
    print_status "Backend: http://localhost:8000"
    print_status "API Docs: http://localhost:8000/docs"
    print_status "Press Ctrl+C to stop all services"
    
    # Wait for processes
    wait
}

# Main execution
main() {
    echo "🚀 SkyMail AI Development Environment"
    echo "====================================="
    
    check_dependencies
    check_env_files
    install_frontend
    install_backend
    start_services
}

# Run main function
main "$@"
