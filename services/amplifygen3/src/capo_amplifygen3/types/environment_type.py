"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentType``."""

from typing import Literal, TypeAlias, cast

EnvironmentType: TypeAlias = Literal[
    "PRODUCTION",
    "PREVIEW",
    "CUSTOM",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> EnvironmentType:
    return cast(EnvironmentType, data)
