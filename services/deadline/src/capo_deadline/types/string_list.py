"""Generated from Smithy shape ``com.amazonaws.deadline#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.string

StringList: TypeAlias = list["capo_deadline.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: StringList) -> list:
    return list(value)
