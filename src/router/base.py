from fastapi import APIRouter  , Depends
from src.config.settings import settings
from src.database.database_config import get_db ,engine
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import inspect

router = APIRouter(tags=["base"])


@router.get("/health")
async def base():
    return {
        "status":"up"
    }

@router.get("/config")
async def get_config():
    # .model_dump() replaces the old .dict() method in Pydantic v2
    return settings.model_dump(exclude={"DATABASE_URL"})

@router.get("/tables")
async def list_tables():
    # Inspection must happen on a connection, not the session 'db'
    def get_names(sync_conn):
        return inspect(sync_conn).get_table_names()

    # We use the engine to bridge the async/sync gap
    async with engine.connect() as conn:
        tables = await conn.run_sync(get_names)
        
    return {"tables": tables}