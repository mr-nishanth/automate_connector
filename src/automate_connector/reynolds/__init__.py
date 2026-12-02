"""Client for the reynolds-connector vehicle lookup API."""

from automate_connector.reynolds.client import ReynoldsClient
from automate_connector.reynolds.dedup import (
    ConflictDetail,
    ConflictingDuplicate,
    DeduplicationResult,
    deduplicate_vehicles,
)
from automate_connector.reynolds.errors import (
    InvalidResponseError,
    ReynoldsError,
    ReynoldsServerError,
    ReynoldsTransportError,
    VehicleNotFoundError,
)
from automate_connector.reynolds.models import VehicleRecord

__all__ = [
    "deduplicate_vehicles",
    "ConflictDetail",
    "ConflictingDuplicate",
    "DeduplicationResult",
    "InvalidResponseError",
    "ReynoldsClient",
    "ReynoldsError",
    "ReynoldsServerError",
    "ReynoldsTransportError",
    "VehicleNotFoundError",
    "VehicleRecord",
]
