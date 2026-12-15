import time
from fastapi import FastAPI,Request,Response
import httpx

app = FastAPI(title="Rate-Limited API Gateway")
BACKEND_URL = "http://127.0.0.1:8001"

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

@app.api_route("/api/{path:path}",methods=["GET","POST","PUT","DELETE","PATCH"])
async def proxy_to_backend(path:str,request:Request):
    target_url=f"{BACKEND_URL}/{path}"
    body=await request.body()
    if request.url.query:
        target_url=f"{target_url}?{request.url.query}"
    headers={
        k:v for k,v in request.headers.items() if k.lower()!="host"
    }
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            backend_response=await client.request(
                method=request.method,url=target_url,content=body if body else None,headers=headers,
            )
    except httpx.RequestError:
        return Response(content='{"detail":"Backend service unavailable"}',status_code=502,media_type="application/json",)
    
    return Response(content=backend_response.content,status_code=backend_response.status_code,media_type=backend_response.headers.get("content_type","application/json"),)