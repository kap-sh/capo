"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#SegmentTemplateFormat``."""

from typing import Literal, TypeAlias, cast

SegmentTemplateFormat: TypeAlias = Literal[
    "NUMBER_WITH_TIMELINE",
    "TIME_WITH_TIMELINE",
    "NUMBER_WITH_DURATION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentTemplateFormat) -> str:
    return value


def _deserialize_json(data: str) -> SegmentTemplateFormat:
    return cast(SegmentTemplateFormat, data)
