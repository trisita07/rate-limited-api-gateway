from fastapi import FastAPI

app=FastAPI(title="dummy backend-service")

@app.get("/")
def backend_root():
    return {"service": "backend", "status": "running"}

@app.get("/items")
def get_items():
    return {"service":"backend","items":["notebook","pen","backpack"]}