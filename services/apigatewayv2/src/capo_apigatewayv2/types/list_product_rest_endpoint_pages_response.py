"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#ListProductRestEndpointPagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of_product_rest_endpoint_page_summary_no_body
    import capo_apigatewayv2.types.__string


class ListProductRestEndpointPagesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_apigatewayv2.types.__list_of_product_rest_endpoint_page_summary_no_body.__listOfProductRestEndpointPageSummaryNoBody"
    ]
    """<p>The elements from this collection.</p>"""
    next_token: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The next page of elements from this collection. Not valid for the last element of the collection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProductRestEndpointPagesResponse:
    out: ListProductRestEndpointPagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_apigatewayv2.types.__list_of_product_rest_endpoint_page_summary_no_body

        out["items"] = (
            capo_apigatewayv2.types.__list_of_product_rest_endpoint_page_summary_no_body._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
