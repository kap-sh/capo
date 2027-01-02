"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#Names``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.name

Names: TypeAlias = list["capo_codeguru_reviewer.types.name.Name"]


# --- restJson1 ser/de ---
def _serialize_json(value: Names) -> list:
    return list(value)
