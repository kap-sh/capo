"""Generated from Smithy shape ``com.amazonaws.qapps#CategoryListInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.category_input

CategoryListInput: TypeAlias = list["capo_qapps.types.category_input.CategoryInput"]


# --- restJson1 ser/de ---
def _serialize_json(value: CategoryListInput) -> list:
    import capo_qapps.types.category_input

    out: list = []
    for item in value:
        out.append(capo_qapps.types.category_input._serialize_json(item))
    return out
