import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient

app = FastAPI(title="ETLAB Alternative API")

# Allow your Vue frontend to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db_client = None

@app.on_event("startup")
async def startup_db_client():
    global db_client
    mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017")
    db_client = AsyncIOMotorClient(mongo_url)
    print("Connected to MongoDB!")

@app.on_event("shutdown")
async def shutdown_db_client():
    db_client.close()
    print("Closed MongoDB connection.")

@app.get("/")
async def root():
    return {"message": "Backend is running!"}

@app.get("/ping-db")
async def ping_db():
    try:
        await db_client.admin.command('ping')
        return {"status": "success", "message": "MongoDB connection is alive and kicking."}
    except Exception as e:
        return {"status": "error", "message": str(e)}
