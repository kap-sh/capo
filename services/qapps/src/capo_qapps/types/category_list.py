"""Generated from Smithy shape ``com.amazonaws.qapps#CategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.category

CategoryList: TypeAlias = list["capo_qapps.types.category.Category"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CategoryList:
    import capo_qapps.types.category

    out: CategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.category._deserialize_json(item))
    return out
