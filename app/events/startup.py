from app.core.clients.binance import BinanceClient
from app.core.redis_helper import RedisHelper


async def on_startup():
    symbols = await BinanceClient.get_all_pairs()
    for pair in symbols:
        RedisHelper.set_pair(pair.symbol, pair.price)


async def on_loop_startup():
    for symbol in RedisHelper.get_keys():
        updated_pair = await BinanceClient.get_pair_by_symbol(symbol)
        RedisHelper.set_pair(
            updated_pair.symbol,
            updated_pair.price,
        )
