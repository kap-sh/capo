"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdatePortalProductRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.__string_min0_max1024
    import capo_apigatewayv2.types.__string_min1_max255
    import capo_apigatewayv2.types.display_order


class UpdatePortalProductRequest(TypedDict, closed=True):
    description: NotRequired[
        "capo_apigatewayv2.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """<p>The description.</p>"""
    display_name: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max255.__stringMin1Max255"
    ]
    """<p>The displayName.</p>"""
    display_order: NotRequired["capo_apigatewayv2.types.display_order.DisplayOrder"]
    """<p>The display order.</p>"""
    portal_product_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal product identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePortalProductRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "display_order" in value:
        import capo_apigatewayv2.types.display_order

        out["displayOrder"] = capo_apigatewayv2.types.display_order._serialize_json(
            value["display_order"]
        )
    return out
