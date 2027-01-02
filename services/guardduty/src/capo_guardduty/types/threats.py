"""Generated from Smithy shape ``com.amazonaws.guardduty#Threats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.threat

Threats: TypeAlias = list["capo_guardduty.types.threat.Threat"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Threats:
    import capo_guardduty.types.threat

    out: Threats = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.threat._deserialize_json(item))
    return out
