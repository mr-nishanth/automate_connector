"""FastAPI application exposing a simple calculator endpoint."""

import math
from typing import Any, Union

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, StrictFloat, StrictInt

Number = Union[StrictInt, StrictFloat]


class AddRequest(BaseModel):
    """Two strict numeric operands. Strings, booleans, null, NaN and Infinity are rejected."""

    model_config = ConfigDict(allow_inf_nan=False, extra="forbid")

    a: Number
    b: Number


class AddResponse(BaseModel):
    result: Number


def _sanitize(value: Any) -> Any:
    """Replace non-finite floats (NaN/Infinity) so the error body is valid strict JSON."""
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    if isinstance(value, dict):
        return {k: _sanitize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_sanitize(v) for v in value]
    return value


app = FastAPI(title="automate-connector API")


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    # Default FastAPI handler would fail to serialise NaN/Infinity echoed back in
    # the error "input" field (json.dumps with allow_nan=False); return 422 regardless.
    content = jsonable_encoder(_sanitize(exc.errors()))
    return JSONResponse(status_code=422, content={"detail": content})


@app.post("/api/v1/calculator/add", response_model=AddResponse)
def add(payload: AddRequest) -> AddResponse:
    return AddResponse(result=payload.a + payload.b)
