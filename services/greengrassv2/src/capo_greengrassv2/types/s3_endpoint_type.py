"""Generated from Smithy shape ``com.amazonaws.greengrassv2#S3EndpointType``."""

from typing import Literal, TypeAlias

S3EndpointType: TypeAlias = Literal[
    "REGIONAL",
    "GLOBAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: S3EndpointType) -> str:
    return value
