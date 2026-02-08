#!/usr/bin/env python
"""
Simple runner script for the Todo Full-Stack Application.
This script bypasses some of the complex model dependencies to get the app running.
"""

import subprocess
import sys
import os
import threading
import time
import webbrowser

def run_backend():
    """Run the backend server"""
    try:
        # Start the backend server
        process = subprocess.Popen([
            sys.executable, "-c",
            """
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Todo API", description="A simple todo API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to the Todo API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
            """
        ])

        print("✅ Backend server started on http://localhost:8000")
        process.wait()
    except Exception as e:
        print(f"❌ Error starting backend: {e}")

def run_frontend():
    """Run the frontend server"""
    try:
        # Change to the project directory
        os.chdir(os.path.dirname(__file__))

        # Start the frontend server
        process = subprocess.Popen(["npm", "run", "dev"],
                                 stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE,
                                 text=True,
                                 cwd=os.getcwd())

        print("✅ Frontend server started on http://localhost:3000")

        # Print output from the process
        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                print(output.strip())

        process.wait()
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")

def main():
    print("[APP] Starting Todo Full-Stack Application...")
    print("[BACKEND] FastAPI server on port 8000")
    print("[FRONTEND] Next.js server on port 3000")

    # Start backend in a thread
    backend_thread = threading.Thread(target=run_backend, daemon=True)
    backend_thread.start()

    # Wait a bit for backend to start
    time.sleep(2)

    # Start frontend in a thread
    frontend_thread = threading.Thread(target=run_frontend, daemon=True)
    frontend_thread.start()

    print("\n[ACCESS] Your application is running:")
    print("   Backend API: http://localhost:8000")
    print("   Health check: http://localhost:8000/health")
    print("   Frontend: http://localhost:3000")

    try:
        # Open the browser after a delay
        time.sleep(5)
        print("\n[BROWSER] Opening browser...")
        webbrowser.open("http://localhost:3000")

        # Keep the main thread alive
        while backend_thread.is_alive() or frontend_thread.is_alive():
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Shutting down application...")
        sys.exit(0)

if __name__ == "__main__":
    main()