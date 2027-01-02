"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfSegmentResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.segment_response

ListOfSegmentResponse: TypeAlias = list[
    "capo_pinpoint.types.segment_response.SegmentResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfSegmentResponse:
    import capo_pinpoint.types.segment_response

    out: ListOfSegmentResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.segment_response._deserialize_json(item))
    return out
