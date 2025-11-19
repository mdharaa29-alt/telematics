from fastapi import FastAPI
from app.routers.telematics_router import router as telematics_router

app = FastAPI(title="Telematics API")

# Include the router without prefix
app.include_router(telematics_router)
