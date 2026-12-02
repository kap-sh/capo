from __future__ import annotations

from typing import Any

from ._endpoint_runtime import (
    Endpoint,
    EndpointError,
    interpolate,
)


class EndpointParams:
    def __init__(self, *, Endpoint: str | None = None):
        self.Endpoint = Endpoint if Endpoint is not None else None


def resolve(p: EndpointParams) -> Endpoint:  # type: ignore
    """Resolve endpoint from parameters using generated ruleset."""
    _locals: dict[str, Any] = {}
    if p.Endpoint is not None:
        return Endpoint(url=p.Endpoint, properties={}, headers={})
    _locals: dict[str, Any] = {}
    return Endpoint(
        url=interpolate("http://localhost:5333/appconfig", p, _locals),
        properties={},
        headers={},
    )
    raise EndpointError("No endpoint rules matched")
