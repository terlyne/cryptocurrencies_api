import aiohttp

from app.core.config import settings
from app.core.schemas.currencies import Symbol, Symbols


class BinanceClient:

    @classmethod
    async def get_all_pairs(
        cls,
        url: str = settings.binance.all_pairs_key_url,
        pairs_limit: int = settings.binance.pairs_limit,
    ) -> list[Symbol]:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                response_json = await response.json()

                parsed_pairs = Symbols(**response_json)
                cutted_pairs = parsed_pairs.symbols[:pairs_limit]

        return cutted_pairs

    @classmethod
    async def get_pair_by_symbol(
        cls,
        symbol: str,
        url: str = settings.binance.pair_key_url,
    ) -> Symbol:
        async with aiohttp.ClientSession() as session:
            url = f"{url}{symbol}"
            async with session.get(url) as response:
                response_json = await response.json()
                parsed_pair = Symbol(**response_json)

        return parsed_pair
