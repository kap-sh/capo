"""Generated from Smithy shape ``com.amazonaws.deadline#MeteredProductSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.metered_product_summary

MeteredProductSummaryList: TypeAlias = list[
    "capo_deadline.types.metered_product_summary.MeteredProductSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MeteredProductSummaryList:
    import capo_deadline.types.metered_product_summary

    out: MeteredProductSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.metered_product_summary._deserialize_json(item))
    return out
