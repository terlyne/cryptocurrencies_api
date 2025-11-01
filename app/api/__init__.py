from fastapi import APIRouter

from app.core.config import settings
from app.api.currencies.views import router as currencies_router


router = APIRouter(prefix=settings.prefix.api)
router.include_router(currencies_router, prefix="/currencies")
