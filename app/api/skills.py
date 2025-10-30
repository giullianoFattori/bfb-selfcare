from fastapi import APIRouter, Depends

from ..deps import get_data_store
from ..store import DataStore

router = APIRouter(prefix="/skills", tags=["skills"])


@router.get("/")
async def list_skills(store: DataStore = Depends(get_data_store)) -> list[dict]:
    return store.read_json("skills.json", default=[])
