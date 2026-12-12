from fastapi import FastAPI

app = FastAPI(title="Rate-Limited API Gateway")


@app.get("/")
def home():
    return {"message": "Gateway is running!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}