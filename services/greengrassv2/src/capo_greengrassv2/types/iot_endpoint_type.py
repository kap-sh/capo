"""Generated from Smithy shape ``com.amazonaws.greengrassv2#IotEndpointType``."""

from typing import Literal, TypeAlias

IotEndpointType: TypeAlias = Literal[
    "fips",
    "standard",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IotEndpointType) -> str:
    return value
