"""Pydantic models for the items API."""

from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    """Payload used to create an item."""

    name: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    price: float = Field(..., ge=0)


class Item(ItemCreate):
    """An item as returned by the API."""

    id: int = Field(..., ge=1)


class ItemList(BaseModel):
    """Collection of items."""

    items: list[Item]
    count: int


class MessageResponse(BaseModel):
    """Simple message response for the root endpoint."""

    message: str


class HealthResponse(BaseModel):
    """Health status response."""

    status: str


class ErrorResponse(BaseModel):
    """Error response body."""

    detail: str
