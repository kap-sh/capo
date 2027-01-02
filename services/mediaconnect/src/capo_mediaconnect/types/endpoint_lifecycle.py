"""Generated from Smithy shape ``com.amazonaws.mediaconnect#EndpointLifecycle``."""

from typing import Literal, TypeAlias, cast

EndpointLifecycle: TypeAlias = Literal[
    "MANAGED",
    "UNMANAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointLifecycle) -> str:
    return value


def _deserialize_json(data: str) -> EndpointLifecycle:
    return cast(EndpointLifecycle, data)
