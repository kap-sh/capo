"""Generated from Smithy shape ``com.amazonaws.qapps#DeleteCategoryInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.uuid

DeleteCategoryInputList: TypeAlias = list["capo_qapps.types.uuid.UUID"]


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCategoryInputList) -> list:
    return list(value)
