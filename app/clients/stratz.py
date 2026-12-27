import aiohttp
import json
from ..core.config import settings

class StratzClient:
    def __init__(self):
        self.api_key = settings.STRATZ_API_KEY
        self.headers = {"Authorization" : f"Bearer {self.api_key}"}
        self.session: aiohttp.ClientSession | None = None

    async def start(self):
        self.session = aiohttp.ClientSession(base_url="https://api.stratz.com/graphql", headers=self.headers)

    async def stop(self):
        if self.session:
            await self.session.close()

    async def _query(self, query: str):
        payload = {
            "query" : query
        }

        async with self.session.post("", json=payload) as response:
            response.raise_for_status()
            return await response.json()

    async def get_heroes(self):
        query_heroes = """
            query HeroQuery {
            heroStats {
                stats(
                groupByPosition: false
                bracketBasicIds: [DIVINE_IMMORTAL]
                ) {
                heroId
                matchCount
                }
            }
            }
            """
        query_positions = """
            query HeroQuery {
            heroStats {
                stats(
                groupByPosition: true
                bracketBasicIds: [DIVINE_IMMORTAL]
                ) {
                heroId
                position
                matchCount
                }
            }
            }
            """
        heroes = await self._query(query_heroes)["data"]["heroStats"]["stats"]
        positions = await self._query(query_positions)["data"]["heroStats"]["stats"]

        return heroes, positions
            
        
