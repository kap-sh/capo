"""Generated from Smithy shape ``com.amazonaws.ram#SourceArnOrAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.string

SourceArnOrAccountList: TypeAlias = list["capo_ram.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceArnOrAccountList) -> list:
    return list(value)
