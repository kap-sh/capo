"""Generated from Smithy shape ``com.amazonaws.groundstation#AzElSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.az_el_segment

AzElSegmentList: TypeAlias = list["capo_groundstation.types.az_el_segment.AzElSegment"]


# --- restJson1 ser/de ---
def _serialize_json(value: AzElSegmentList) -> list:
    import capo_groundstation.types.az_el_segment

    out: list = []
    for item in value:
        out.append(capo_groundstation.types.az_el_segment._serialize_json(item))
    return out
