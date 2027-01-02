"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductApiPageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.product_api_page_summary_no_body

ProductApiPageList: TypeAlias = list[
    "capo_apiportal.types.product_api_page_summary_no_body.ProductApiPageSummaryNoBody"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProductApiPageList:
    import capo_apiportal.types.product_api_page_summary_no_body

    out: ProductApiPageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apiportal.types.product_api_page_summary_no_body._deserialize_json(
                item
            )
        )
    return out
