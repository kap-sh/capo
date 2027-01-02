"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfOutputGroupDetail``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.output_group_detail

__listOfOutputGroupDetail: TypeAlias = list[
    "capo_mediaconvert.types.output_group_detail.OutputGroupDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfOutputGroupDetail:
    import capo_mediaconvert.types.output_group_detail

    out: __listOfOutputGroupDetail = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.output_group_detail._deserialize_json(item))
    return out
