from pydantic import BaseModel


class Symbol(BaseModel):
    symbol: str
    price: str | None = None


class Symbols(BaseModel):
    symbols: list[Symbol]
