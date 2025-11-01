from fastapi import APIRouter

from app.core.redis_helper import RedisHelper
from app.api.currencies.schemas import Symbol

router = APIRouter(tags=["Currencies"])


@router.get("/{pair}/")
async def get_currency_pair(
    pair: str,
):
    if pair not in [s.encode("utf-8") for s in RedisHelper.get_keys()]:
        return {
            "error": "This pair doesn't exists",
        }

    return {
        "pair": pair,
        "price": RedisHelper.get_pair(pair),
    }
