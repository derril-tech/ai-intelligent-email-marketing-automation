# Development Scripts

This directory contains scripts to help with development and deployment of SkyMail AI.

## Available Scripts

### `dev.sh` (Linux/macOS)
A comprehensive development script that:
- Checks for required dependencies (Node.js, npm, Python, pip)
- Creates environment files from examples if they don't exist
- Installs frontend and backend dependencies
- Starts both frontend and backend services concurrently
- Provides colored output and error handling

**Usage:**
```bash
chmod +x scripts/dev.sh
./scripts/dev.sh
```

### `dev.bat` (Windows)
Windows equivalent of the development script with the same functionality.

**Usage:**
```cmd
scripts\dev.bat
```

## What the Scripts Do

1. **Dependency Check**: Verify that Node.js, npm, Python, and pip are installed
2. **Environment Setup**: Create `.env.local` and `.env` files from examples if they don't exist
3. **Frontend Setup**: Install npm dependencies if `node_modules` doesn't exist
4. **Backend Setup**: Create Python virtual environment and install dependencies
5. **Service Startup**: Start both frontend (port 3000) and backend (port 8000) services

## Manual Commands

If you prefer to run services manually:

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Troubleshooting

### Common Issues

1. **Permission Denied**: Make sure the script is executable (`chmod +x scripts/dev.sh`)
2. **Port Already in Use**: Stop any existing services on ports 3000 and 8000
3. **Python Virtual Environment**: The script creates a `venv` directory in the backend folder
4. **Node Modules**: The script checks for `node_modules` and installs if missing

### Environment Variables

The scripts automatically create environment files from examples:
- `frontend/.env.local` from `frontend/env.example`
- `backend/.env` from `backend/env.example`

Make sure to configure these files with your actual API keys and settings before running the application.
