"""Generated from Smithy shape ``com.amazonaws.mgn#ImportIDsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.import_id

ImportIDsFilter: TypeAlias = list["capo_mgn.types.import_id.ImportID"]


# --- restJson1 ser/de ---
def _serialize_json(value: ImportIDsFilter) -> list:
    return list(value)
