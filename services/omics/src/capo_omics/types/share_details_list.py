"""Generated from Smithy shape ``com.amazonaws.omics#ShareDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.share_details

ShareDetailsList: TypeAlias = list["capo_omics.types.share_details.ShareDetails"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ShareDetailsList:
    import capo_omics.types.share_details

    out: ShareDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.share_details._deserialize_json(item))
    return out
