"""Generated from Smithy shape ``com.amazonaws.inspector2#FindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.finding

FindingList: TypeAlias = list["capo_inspector2.types.finding.Finding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingList:
    import capo_inspector2.types.finding

    out: FindingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.finding._deserialize_json(item))
    return out
