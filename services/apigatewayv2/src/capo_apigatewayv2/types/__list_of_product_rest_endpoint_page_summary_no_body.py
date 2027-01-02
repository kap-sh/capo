"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfProductRestEndpointPageSummaryNoBody``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.product_rest_endpoint_page_summary_no_body

__listOfProductRestEndpointPageSummaryNoBody: TypeAlias = list[
    "capo_apigatewayv2.types.product_rest_endpoint_page_summary_no_body.ProductRestEndpointPageSummaryNoBody"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfProductRestEndpointPageSummaryNoBody:
    import capo_apigatewayv2.types.product_rest_endpoint_page_summary_no_body

    out: __listOfProductRestEndpointPageSummaryNoBody = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apigatewayv2.types.product_rest_endpoint_page_summary_no_body._deserialize_json(
                item
            )
        )
    return out
