from fastapi import APIRouter
from backend.app.api.endpoints.ws import router as ws_router

api_router = APIRouter()
api_router.include_router(ws_router)
