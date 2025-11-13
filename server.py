from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/api/data")
async def get_data():
    return {
        "status": "success",
        "data": {
            "name": "FastAPI",
            "version": "0.1.0",
            "items": ["item1", "item2", "item3"]
        }
    }

@app.post("/api/echo")
async def echo(data: dict):
    return {
        "status": "success",
        "echo": data
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
