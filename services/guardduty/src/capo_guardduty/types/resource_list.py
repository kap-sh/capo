"""Generated from Smithy shape ``com.amazonaws.guardduty#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.string

ResourceList: TypeAlias = list["capo_guardduty.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceList) -> list:
    return list(value)
