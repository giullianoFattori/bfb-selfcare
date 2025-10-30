from fastapi import APIRouter, Depends

from ..deps import get_data_store
from ..store import DataStore

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("/")
async def list_projects(store: DataStore = Depends(get_data_store)) -> list[dict]:
    return store.read_json("projects.json", default=[])
