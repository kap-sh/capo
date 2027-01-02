"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfWarningGroup``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.warning_group

__listOfWarningGroup: TypeAlias = list[
    "capo_mediaconvert.types.warning_group.WarningGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfWarningGroup:
    import capo_mediaconvert.types.warning_group

    out: __listOfWarningGroup = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.warning_group._deserialize_json(item))
    return out
