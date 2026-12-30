"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SelectedPropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.string

SelectedPropertyList: TypeAlias = list["capo_iottwinmaker.types.string.String"]


# --- restJson1 ser/de ---
def serialize_json(value: SelectedPropertyList) -> list:
    return list(value)
