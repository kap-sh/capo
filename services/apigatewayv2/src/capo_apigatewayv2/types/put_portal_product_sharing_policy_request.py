"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#PutPortalProductSharingPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.__string_min1_max307200


class PutPortalProductSharingPolicyRequest(TypedDict, closed=True):
    policy_document: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max307200.__stringMin1Max307200"
    ]
    """<p>The product sharing policy.</p>"""
    portal_product_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal product identifier.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutPortalProductSharingPolicyRequest) -> dict:
    out: dict = {}
    if "policy_document" in value:
        out["policyDocument"] = value["policy_document"]
    return out


def deserialize_json(data: dict) -> PutPortalProductSharingPolicyRequest:
    out: PutPortalProductSharingPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    if data.get("PortalProductId") is not None:
        out["portal_product_id"] = data["PortalProductId"]
    else:
        out["portal_product_id"] = ""
    return out
