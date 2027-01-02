"""Generated from Smithy shape ``com.amazonaws.securityagent#FindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.finding

FindingList: TypeAlias = list["capo_securityagent.types.finding.Finding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingList:
    import capo_securityagent.types.finding

    out: FindingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.finding._deserialize_json(item))
    return out
