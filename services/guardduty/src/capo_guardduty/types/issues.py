"""Generated from Smithy shape ``com.amazonaws.guardduty#Issues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

Issues: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Issues:
    return [item for item in data if item is not None]
