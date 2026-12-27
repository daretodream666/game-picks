from fastapi import APIRouter

from app.schemas.dota import DotaRequest, DotaResponse
from app.services.dota_service import DotaService

dota_api_router = APIRouter(prefix="/api/dota")

@dota_api_router.get("/recommend")
async def recommend(request: DotaRequest) -> DotaResponse:
    return await DotaService.recommend(request)
