try:
    from fastapi import FastAPI
    print("[SUCCESS] FastAPI imported successfully")

    app = FastAPI()
    print("[SUCCESS] FastAPI app created successfully")

    @app.get("/")
    def read_root():
        return {"Hello": "World"}

    print("[SUCCESS] Route added successfully")

except Exception as e:
    print(f"[ERROR] Error importing FastAPI: {e}")
    import traceback
    traceback.print_exc()