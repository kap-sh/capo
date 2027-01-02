"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RevokeFlowEntitlementResponse``."""

from typing_extensions import NotRequired, TypedDict


class RevokeFlowEntitlementResponse(TypedDict, closed=True):
    entitlement_arn: NotRequired["str"]
    """<p> The ARN of the entitlement that was revoked.</p>"""
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that the entitlement was revoked from.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RevokeFlowEntitlementResponse:
    out: RevokeFlowEntitlementResponse = {}  # type: ignore[typeddict-item]
    if data.get("entitlementArn") is not None:
        out["entitlement_arn"] = data["entitlementArn"]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    return out
