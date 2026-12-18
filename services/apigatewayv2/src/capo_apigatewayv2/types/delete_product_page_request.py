"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteProductPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteProductPageRequest(TypedDict, closed=True):
    portal_product_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal product identifier.</p>"""
    product_page_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal product identifier.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProductPageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProductPageRequest:
    out: DeleteProductPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("PortalProductId") is not None:
        out["portal_product_id"] = data["PortalProductId"]
    else:
        out["portal_product_id"] = ""
    if data.get("ProductPageId") is not None:
        out["product_page_id"] = data["ProductPageId"]
    else:
        out["product_page_id"] = ""
    return out
