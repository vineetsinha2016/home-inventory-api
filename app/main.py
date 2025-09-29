from fastapi import FastAPI
from .config import settings
from .routers import health, items

app = FastAPI(title=settings.app_name)
app.include_router(health.router)
app.include_router(items.router)
