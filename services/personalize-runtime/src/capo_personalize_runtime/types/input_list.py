"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#InputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_runtime.types.item_id

InputList: TypeAlias = list["capo_personalize_runtime.types.item_id.ItemID"]


# --- restJson1 ser/de ---
def _serialize_json(value: InputList) -> list:
    return list(value)
