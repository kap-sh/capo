"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductPageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.product_page_summary_no_body

ProductPageList: TypeAlias = list[
    "capo_apiportal.types.product_page_summary_no_body.ProductPageSummaryNoBody"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProductPageList:
    import capo_apiportal.types.product_page_summary_no_body

    out: ProductPageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apiportal.types.product_page_summary_no_body._deserialize_json(item)
        )
    return out
