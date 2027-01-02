"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfOutputDetail``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.output_detail

__listOfOutputDetail: TypeAlias = list[
    "capo_mediaconvert.types.output_detail.OutputDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfOutputDetail:
    import capo_mediaconvert.types.output_detail

    out: __listOfOutputDetail = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.output_detail._deserialize_json(item))
    return out
