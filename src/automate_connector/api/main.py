"""FastAPI application factory and entry point.

Run with: uvicorn automate_connector.api.main:app
"""

from fastapi import FastAPI

from automate_connector.api.routes import items_router, root_router
from automate_connector.api.store import ItemStore


def create_app() -> FastAPI:
    """Build the FastAPI application with a fresh in-memory store."""
    app = FastAPI(
        title="Automate Connector API",
        version="0.1.0",
        description="Sample CRUD-style API for items.",
    )
    app.state.store = ItemStore()
    app.include_router(root_router)
    app.include_router(items_router)
    return app


app = create_app()
