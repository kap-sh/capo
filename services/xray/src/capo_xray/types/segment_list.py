"""Generated from Smithy shape ``com.amazonaws.xray#SegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.segment

SegmentList: TypeAlias = list["capo_xray.types.segment.Segment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SegmentList:
    import capo_xray.types.segment

    out: SegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.segment._deserialize_json(item))
    return out
