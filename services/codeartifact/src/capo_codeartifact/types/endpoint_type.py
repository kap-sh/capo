"""Generated from Smithy shape ``com.amazonaws.codeartifact#EndpointType``."""

from typing import Literal, TypeAlias

EndpointType: TypeAlias = Literal[
    "dualstack",
    "ipv4",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointType) -> str:
    return value
