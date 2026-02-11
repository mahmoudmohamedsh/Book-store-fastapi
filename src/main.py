from fastapi import FastAPI 
from contextlib import asynccontextmanager


from src.database.database_config import  engine
from src.models.base import Base
# routers
from src.router.base import router as base_router
from src.router.auth import router as auth_router
from src.router.books import router as books_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    from src.models.user import User
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(base_router)
app.include_router(auth_router)
app.include_router(books_router)