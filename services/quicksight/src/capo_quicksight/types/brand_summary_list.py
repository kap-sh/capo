"""Generated from Smithy shape ``com.amazonaws.quicksight#BrandSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.brand_summary

BrandSummaryList: TypeAlias = list["capo_quicksight.types.brand_summary.BrandSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BrandSummaryList:
    import capo_quicksight.types.brand_summary

    out: BrandSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.brand_summary._deserialize_json(item))
    return out
