"""Generated from Smithy shape ``com.amazonaws.entityresolution#ServiceType``."""

from typing import Literal, TypeAlias, cast

ServiceType: TypeAlias = Literal[
    "ASSIGNMENT",
    "ID_MAPPING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ServiceType:
    return cast(ServiceType, data)
