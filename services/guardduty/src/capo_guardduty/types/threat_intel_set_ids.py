"""Generated from Smithy shape ``com.amazonaws.guardduty#ThreatIntelSetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

ThreatIntelSetIds: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThreatIntelSetIds:
    return [item for item in data if item is not None]
