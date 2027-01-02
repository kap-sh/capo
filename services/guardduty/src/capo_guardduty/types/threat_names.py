"""Generated from Smithy shape ``com.amazonaws.guardduty#ThreatNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

ThreatNames: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThreatNames:
    return [item for item in data if item is not None]
