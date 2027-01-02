"""Generated from Smithy shape ``com.amazonaws.amplifygen3#SourceType``."""

from typing import Literal, TypeAlias, cast

SourceType: TypeAlias = Literal[
    "SOURCE_CODE",
    "PREBUILT_ARTIFACT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceType) -> str:
    return value


def _deserialize_json(data: str) -> SourceType:
    return cast(SourceType, data)
