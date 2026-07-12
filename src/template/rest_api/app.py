"""REST API implementations for the template project."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional


class Item(BaseModel):
    """A sample item model."""
    name: str
    description: Optional[str] = None
    price: float


class ItemResponse(BaseModel):
    """Response model for items."""
    id: int
    name: str
    description: Optional[str] = None
    price: float


# In-memory storage for demonstration
items_db: list[ItemResponse] = []
next_id: int = 1


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="Template REST API",
        description="A sample REST API built with FastAPI",
        version="0.1.0"
    )

    @app.get("/")
    async def root():
        """Root endpoint."""
        return {"message": "Welcome to the Template REST API"}

    @app.get("/items", response_model=list[ItemResponse])
    async def get_items():
        """Get all items."""
        return items_db

    @app.get("/items/{item_id}", response_model=ItemResponse)
    async def get_item(item_id: int):
        """Get a specific item by ID."""
        item = next((i for i in items_db if i.id == item_id), None)
        if item is None:
            raise HTTPException(status_code=404, detail="Item not found")
        return item

    @app.post("/items", response_model=ItemResponse, status_code=201)
    async def create_item(item: Item):
        """Create a new item."""
        global next_id
        new_item = ItemResponse(
            id=next_id,
            name=item.name,
            description=item.description,
            price=item.price
        )
        items_db.append(new_item)
        next_id += 1
        return new_item

    @app.delete("/items/{item_id}", status_code=204)
    async def delete_item(item_id: int):
        """Delete an item by ID."""
        global items_db
        original_length = len(items_db)
        items_db = [i for i in items_db if i.id != item_id]
        if len(items_db) == original_length:
            raise HTTPException(status_code=404, detail="Item not found")

    return app


app = create_app()
