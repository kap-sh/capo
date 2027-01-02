"""Generated from Smithy shape ``com.amazonaws.eks#CategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.category

CategoryList: TypeAlias = list["capo_eks.types.category.Category"]


# --- restJson1 ser/de ---
def _serialize_json(value: CategoryList) -> list:
    import capo_eks.types.category

    out: list = []
    for item in value:
        out.append(capo_eks.types.category._serialize_json(item))
    return out
