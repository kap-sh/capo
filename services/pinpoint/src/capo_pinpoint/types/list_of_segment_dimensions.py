"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfSegmentDimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.segment_dimensions

ListOfSegmentDimensions: TypeAlias = list[
    "capo_pinpoint.types.segment_dimensions.SegmentDimensions"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfSegmentDimensions) -> list:
    import capo_pinpoint.types.segment_dimensions

    out: list = []
    for item in value:
        out.append(capo_pinpoint.types.segment_dimensions._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfSegmentDimensions:
    import capo_pinpoint.types.segment_dimensions

    out: ListOfSegmentDimensions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.segment_dimensions._deserialize_json(item))
    return out
