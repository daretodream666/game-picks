from fastapi import APIRouter

from app.schemas.league import LeagueRequest, LeagueResponse
from app.services import league_service

league_api_router = APIRouter(prefix="/api/league")

@league_api_router.get("/recommend")
async def recommend(request: LeagueRequest) -> LeagueResponse:
    return await league_service.recommend(request)
