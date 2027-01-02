"""Generated from Smithy shape ``com.amazonaws.groundstation#EndpointStatus``."""

from typing import Literal, TypeAlias, cast

EndpointStatus: TypeAlias = Literal[
    "created",
    "creating",
    "deleted",
    "deleting",
    "failed",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointStatus) -> str:
    return value


def _deserialize_json(data: str) -> EndpointStatus:
    return cast(EndpointStatus, data)
