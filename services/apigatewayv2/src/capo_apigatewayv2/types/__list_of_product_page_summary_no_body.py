"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfProductPageSummaryNoBody``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.product_page_summary_no_body

__listOfProductPageSummaryNoBody: TypeAlias = list[
    "capo_apigatewayv2.types.product_page_summary_no_body.ProductPageSummaryNoBody"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfProductPageSummaryNoBody:
    import capo_apigatewayv2.types.product_page_summary_no_body

    out: __listOfProductPageSummaryNoBody = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apigatewayv2.types.product_page_summary_no_body._deserialize_json(item)
        )
    return out
