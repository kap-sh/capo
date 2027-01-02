"""Generated from Smithy shape ``com.amazonaws.inspector2#FindingDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.finding_detail

FindingDetails: TypeAlias = list["capo_inspector2.types.finding_detail.FindingDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingDetails:
    import capo_inspector2.types.finding_detail

    out: FindingDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.finding_detail._deserialize_json(item))
    return out
