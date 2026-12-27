from pydantic import BaseModel

class DotaRequest(BaseModel):
    allies: list[int] = []
    enemies: list[int] = []
    bracket: str = "DIVINE_IMMORTAL"
    position: str = ""
    safe_mode: bool = True

class DotaResponse(BaseModel):
    heroes: dict


