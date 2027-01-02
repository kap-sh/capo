"""Generated from Smithy shape ``com.amazonaws.mediatailor#AdMarkupType``."""

from typing import Literal, TypeAlias, cast

AdMarkupType: TypeAlias = Literal[
    "DATERANGE",
    "SCTE35_ENHANCED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AdMarkupType) -> str:
    return value


def _deserialize_json(data: str) -> AdMarkupType:
    return cast(AdMarkupType, data)
