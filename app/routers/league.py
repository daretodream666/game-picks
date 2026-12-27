from fastapi import APIRouter
from ..schemas.league import LeagueRequest, LeagueResponse
import services.league_service as league_service

league_api_router = APIRouter(prefix="/api/league")

@league_api_router.get("/recommend")
async def recommend(request: LeagueRequest) -> LeagueResponse:
    return await league_service.recommend(request)