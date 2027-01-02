"""Generated from Smithy shape ``com.amazonaws.guardduty#TrustedEntitySetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

TrustedEntitySetIds: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrustedEntitySetIds:
    return [item for item in data if item is not None]
