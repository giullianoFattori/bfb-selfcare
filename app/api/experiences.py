from fastapi import APIRouter, Depends

from ..deps import get_data_store
from ..store import DataStore

router = APIRouter(prefix="/experiences", tags=["experiences"])


@router.get("/")
async def list_experiences(store: DataStore = Depends(get_data_store)) -> list[dict]:
    return store.read_json("experiences.json", default=[])
