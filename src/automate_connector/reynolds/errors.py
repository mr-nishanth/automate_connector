"""Error types raised by the Reynolds client."""


class ReynoldsError(Exception):
    """Base error for Reynolds client failures."""


class VehicleNotFoundError(ReynoldsError):
    """The requested VIN is well-formed but unknown (HTTP 404)."""


class ReynoldsServerError(ReynoldsError):
    """Server kept returning 5xx responses after all retry attempts."""


class ReynoldsTransportError(ReynoldsError):
    """Timeouts or transport failures persisted after all retry attempts."""


class InvalidVinError(ReynoldsError):
    """The VIN was rejected locally before any request was sent."""


class InvalidResponseError(ReynoldsError):
    """A response could not be parsed into the expected contract shape."""
