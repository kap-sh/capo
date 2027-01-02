"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ImageSelectorType``."""

from typing import Literal, TypeAlias, cast

ImageSelectorType: TypeAlias = Literal[
    "SERVER_TIMESTAMP",
    "PRODUCER_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ImageSelectorType) -> str:
    return value


def _deserialize_json(data: str) -> ImageSelectorType:
    return cast(ImageSelectorType, data)
