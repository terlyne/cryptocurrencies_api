from pydantic import BaseModel


class Pair(BaseModel):
    symbol: str
    price: str | None = None


class Symbols(BaseModel):
    symbols: list[Pair]
