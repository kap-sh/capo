"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#GetPortalProductSharingPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min1_max307200
    import capo_apigatewayv2.types.__string_min10_max30_pattern_az09


class GetPortalProductSharingPolicyResponse(TypedDict, closed=True):
    policy_document: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max307200.__stringMin1Max307200"
    ]
    """<p>The product sharing policy.</p>"""
    portal_product_id: NotRequired[
        "capo_apigatewayv2.types.__string_min10_max30_pattern_az09.__stringMin10Max30PatternAZ09"
    ]
    """<p>The portal product identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPortalProductSharingPolicyResponse:
    out: GetPortalProductSharingPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    if data.get("portalProductId") is not None:
        out["portal_product_id"] = data["portalProductId"]
    return out
