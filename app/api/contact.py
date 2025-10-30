from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, EmailStr

from ..deps import get_data_store
from ..store import DataStore

router = APIRouter(prefix="/contact", tags=["contact"])


class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    message: str


@router.get("/", response_model=dict[str, Any])
async def get_contact(store: DataStore = Depends(get_data_store)) -> dict[str, Any]:
    return store.read_json("contact.json", default={})


@router.post("/messages", status_code=status.HTTP_201_CREATED)
async def submit_message(
    payload: ContactMessage, store: DataStore = Depends(get_data_store)
) -> dict[str, str]:
    entry = payload.model_dump()
    entry["received_at"] = datetime.now(timezone.utc).isoformat()
    store.append_json("contact_inbox.json", entry)
    return {"status": "received"}
