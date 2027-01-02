"""Generated from Smithy shape ``com.amazonaws.xray#InsightCategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.insight_category

InsightCategoryList: TypeAlias = list[
    "capo_xray.types.insight_category.InsightCategory"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightCategoryList:
    import capo_xray.types.insight_category

    out: InsightCategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.insight_category._deserialize_json(item))
    return out
