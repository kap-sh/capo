"""Generated from Smithy shape ``com.amazonaws.guardduty#VolumeDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.volume_detail

VolumeDetails: TypeAlias = list["capo_guardduty.types.volume_detail.VolumeDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VolumeDetails:
    import capo_guardduty.types.volume_detail

    out: VolumeDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.volume_detail._deserialize_json(item))
    return out
