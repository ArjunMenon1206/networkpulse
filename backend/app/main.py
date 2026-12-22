from contextlib import asynccontextmanager
import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, targets
from app.services.monitor_service import monitor_engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    monitor_task = asyncio.create_task(monitor_engine())

    yield

    monitor_task.cancel()

    try:
        await monitor_task
    except asyncio.CancelledError:
        print("Monitor engine stopped.")

# Create FastAPI application
app = FastAPI(
    title="NetworkPulse API",
    description="Backend API for NetworkPulse",
    version="1.0.0",
    lifespan = lifespan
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


