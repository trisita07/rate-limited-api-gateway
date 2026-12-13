import time
from fastapi import FastAPI,Request

app = FastAPI(title="Rate-Limited API Gateway")

@app.middleware("http")
async def log_requests(request:Request,call_next):
    start_time=time.perf_counter()
    response=await call_next(request)
    elapsed_ms=(time.perf_counter()-start_time)*1000
    print(
        f"{request.method}{request.url.path}->"
        f"{response.status_code}({elapsed_ms:.2f}ms)"
    )
    return response

@app.get("/")
def home():
    return {"message": "Gateway is running!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}