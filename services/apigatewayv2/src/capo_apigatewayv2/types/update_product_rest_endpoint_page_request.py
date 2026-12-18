"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateProductRestEndpointPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.endpoint_display_content
    import capo_apigatewayv2.types.try_it_state


class UpdateProductRestEndpointPageRequest(TypedDict, closed=True):
    display_content: NotRequired[
        "capo_apigatewayv2.types.endpoint_display_content.EndpointDisplayContent"
    ]
    """<p>The display content.</p>"""
    portal_product_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal product identifier.</p>"""
    product_rest_endpoint_page_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The product REST endpoint identifier.</p>"""
    try_it_state: NotRequired["capo_apigatewayv2.types.try_it_state.TryItState"]
    """<p>The try it state of a product REST endpoint page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProductRestEndpointPageRequest) -> dict:
    out: dict = {}
    if "display_content" in value:
        import capo_apigatewayv2.types.endpoint_display_content

        out["displayContent"] = (
            capo_apigatewayv2.types.endpoint_display_content.serialize_json(
                value["display_content"]
            )
        )
    if "try_it_state" in value:
        import capo_apigatewayv2.types.try_it_state

        out["tryItState"] = capo_apigatewayv2.types.try_it_state.serialize_json(
            value["try_it_state"]
        )
    return out


def deserialize_json(data: dict) -> UpdateProductRestEndpointPageRequest:
    out: UpdateProductRestEndpointPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("displayContent") is not None:
        import capo_apigatewayv2.types.endpoint_display_content

        out["display_content"] = (
            capo_apigatewayv2.types.endpoint_display_content.deserialize_json(
                data["displayContent"]
            )
        )
    if data.get("PortalProductId") is not None:
        out["portal_product_id"] = data["PortalProductId"]
    else:
        out["portal_product_id"] = ""
    if data.get("ProductRestEndpointPageId") is not None:
        out["product_rest_endpoint_page_id"] = data["ProductRestEndpointPageId"]
    else:
        out["product_rest_endpoint_page_id"] = ""
    if data.get("tryItState") is not None:
        import capo_apigatewayv2.types.try_it_state

        out["try_it_state"] = capo_apigatewayv2.types.try_it_state.deserialize_json(
            data["tryItState"]
        )
    return out
