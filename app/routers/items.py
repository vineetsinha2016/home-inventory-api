from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict

# Create a router instance for /items endpoints
router = APIRouter(prefix="/items", tags=["items"])

# Define the schema for an Item
class Item(BaseModel):
    id: int
    name: str
    category: str | None = None  # optional field

# Fake in-memory "database" for now
_DB: Dict[int, Item] = {}

# POST /items → create a new item
@router.post("", status_code=201)
def create_item(item: Item):
    if item.id in _DB:
        raise HTTPException(status_code=409, detail="Item id exists")
    _DB[item.id] = item
    return item

# GET /items/{item_id} → fetch a single item by ID
@router.get("/{item_id}")
def get_item(item_id: int):
    item = _DB.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return item

# GET /items → list all items
@router.get("")
def list_items():
    return list(_DB.values())
