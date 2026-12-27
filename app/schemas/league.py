from pydantic import BaseModel

class LeagueRequest(BaseModel):
    allies: list[str]
    enemies: list[str]
    role: str
    safe_mode: bool

class LeagueResponse(BaseModel):
    champions: list[str]