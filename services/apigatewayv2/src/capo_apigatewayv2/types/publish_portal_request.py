"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#PublishPortalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.__string_min0_max1024


class PublishPortalRequest(TypedDict, closed=True):
    description: NotRequired[
        "capo_apigatewayv2.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """<p>The description of the portal. When the portal is published, this description becomes the last published description.</p>"""
    portal_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PublishPortalRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    return out
