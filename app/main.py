import sys
from pathlib import Path

import uvicorn
from fastapi import FastAPI

# add root directory to Python Path
ROOT_DIR = Path(__file__).parent.parent
sys.path.append(str(ROOT_DIR))

from app.core.config import settings
from app.api import router as api_router


app = FastAPI()
app.include_router(api_router)


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.run.host,
        port=settings.run.port,
        reload=settings.run.reload,
    )
