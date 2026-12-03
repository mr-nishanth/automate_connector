"""FastAPI server for the automate connector."""

from automate_connector.api.main import app, create_app

__all__ = ["app", "create_app"]
