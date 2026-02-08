from main import app
import uvicorn

if __name__ == "__main__":
    print("Starting server on http://127.0.0.1:8001")
    uvicorn.run(app, host="127.0.0.1", port=8001, reload=False)