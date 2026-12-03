"""HTTP routes for the items API and basic service endpoints."""

from fastapi import APIRouter, HTTPException, Request, status

from automate_connector.api.schemas import (
    ErrorResponse,
    HealthResponse,
    Item,
    ItemCreate,
    ItemList,
    MessageResponse,
)
from automate_connector.api.store import ItemStore

root_router = APIRouter()
items_router = APIRouter(prefix="/api/v1/items", tags=["items"])


def get_store(request: Request) -> ItemStore:
    store: ItemStore = request.app.state.store
    return store


@root_router.get("/", response_model=MessageResponse)
def read_root() -> MessageResponse:
    return MessageResponse(message="Welcome to the automate connector API")


@root_router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@items_router.get("", response_model=ItemList)
def list_items(request: Request) -> ItemList:
    items = get_store(request).list_items()
    return ItemList(items=items, count=len(items))


@items_router.get(
    "/{item_id}",
    response_model=Item,
    responses={404: {"model": ErrorResponse, "description": "Item not found"}},
)
def get_item(item_id: int, request: Request) -> Item:
    item = get_store(request).get(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Item {item_id} not found")
    return item


@items_router.post(
    "",
    response_model=Item,
    status_code=status.HTTP_201_CREATED,
)
def create_item(payload: ItemCreate, request: Request) -> Item:
    return get_store(request).create(payload)
