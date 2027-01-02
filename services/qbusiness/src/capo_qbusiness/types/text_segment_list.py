"""Generated from Smithy shape ``com.amazonaws.qbusiness#TextSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.text_segment

TextSegmentList: TypeAlias = list["capo_qbusiness.types.text_segment.TextSegment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TextSegmentList:
    import capo_qbusiness.types.text_segment

    out: TextSegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.text_segment._deserialize_json(item))
    return out
