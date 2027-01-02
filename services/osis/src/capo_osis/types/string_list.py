"""Generated from Smithy shape ``com.amazonaws.osis#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.string

StringList: TypeAlias = list["capo_osis.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: StringList) -> list:
    return list(value)
