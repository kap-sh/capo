"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowEntitlementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.entitlement


class UpdateFlowEntitlementResponse(TypedDict, closed=True):
    entitlement: NotRequired["capo_mediaconnect.types.entitlement.Entitlement"]
    """<p> The new configuration of the entitlement that you updated.</p>"""
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that this entitlement was granted on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateFlowEntitlementResponse:
    out: UpdateFlowEntitlementResponse = {}  # type: ignore[typeddict-item]
    if data.get("entitlement") is not None:
        import capo_mediaconnect.types.entitlement

        out["entitlement"] = capo_mediaconnect.types.entitlement._deserialize_json(
            data["entitlement"]
        )
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    return out
