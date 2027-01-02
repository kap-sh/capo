"""Generated from Smithy shape ``com.amazonaws.qapps#CategoriesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.category

CategoriesList: TypeAlias = list["capo_qapps.types.category.Category"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CategoriesList:
    import capo_qapps.types.category

    out: CategoriesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.category._deserialize_json(item))
    return out
