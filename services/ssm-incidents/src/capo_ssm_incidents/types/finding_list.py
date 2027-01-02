"""Generated from Smithy shape ``com.amazonaws.ssmincidents#FindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.finding

FindingList: TypeAlias = list["capo_ssm_incidents.types.finding.Finding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingList:
    import capo_ssm_incidents.types.finding

    out: FindingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_incidents.types.finding._deserialize_json(item))
    return out
