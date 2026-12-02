"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppEnvironmentType``."""

from typing import Literal, TypeAlias, cast

AppEnvironmentType: TypeAlias = Literal[
    "PRODUCTION",
    "PREVIEW",
]


# --- restJson1 ser/de ---
def serialize_json(value: AppEnvironmentType) -> str:
    return value


def deserialize_json(data: str) -> AppEnvironmentType:
    return cast(AppEnvironmentType, data)
