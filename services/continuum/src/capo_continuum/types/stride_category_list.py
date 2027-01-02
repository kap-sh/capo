"""Generated from Smithy shape ``com.amazonaws.continuum#StrideCategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.stride_category

StrideCategoryList: TypeAlias = list[
    "capo_continuum.types.stride_category.StrideCategory"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StrideCategoryList:
    import capo_continuum.types.stride_category

    out: StrideCategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.stride_category._deserialize_json(item))
    return out
