import json
from collections import defaultdict

from app.clients.stratz import StratzClient as stratz
from app.schemas.dota import DotaRequest

MIN_PCT = 5.00
MIN_COUNT = 150

class DotaService():
    async def recommend(request: DotaRequest):
        counters = await stratz.get_counters(request.enemies, request.bracket, request.position)
        allies = await stratz.get_allies(request.allies, request.bracket, request.position)
        return DotaService.calculate_best(counters,allies)

    def calculate_best(counters,allies):
        return

    async def update_positions():
        heroes, positions = stratz.get_heroes()
        heroes = json.load(heroes)
        positions_raw = json.load(positions)

        totals = {row['heroId']: row['matchCount'] for row in heroes}

        positions_by_hero = defaultdict(dict)
        for row in positions_raw:
            positions_by_hero[row['heroId']][row['position']] = row['matchCount']

        hero_positions = {}

        for hero_id, total in totals.items():
            pos = positions_by_hero.get(hero_id, {})
            viable = [
                p for p, count in pos.items()
                if total and (count / total * 100) >= MIN_PCT and count >= MIN_COUNT
            ]
            hero_positions[hero_id] = viable

        return hero_positions
