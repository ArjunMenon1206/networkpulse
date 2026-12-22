
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, targets

# Create FastAPI application
app = FastAPI(
    title="NetworkPulse API",
    description="Backend API for NetworkPulse",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include authentication router
app.include_router(auth.router)

# Include targets router
app.include_router(targets.router)


#Health Check endpoint
@app.get("/health")
def health_check():
    return {'status' : 'ok'}
