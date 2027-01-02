"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowEntitlementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_string
    import capo_mediaconnect.types.entitlement_status
    import capo_mediaconnect.types.flow_arn
    import capo_mediaconnect.types.update_encryption


class UpdateFlowEntitlementRequest(TypedDict, closed=True):
    description: NotRequired["str"]
    """<p> A description of the entitlement. This description appears only on the MediaConnect console and will not be seen by the subscriber or end user.</p>"""
    encryption: NotRequired[
        "capo_mediaconnect.types.update_encryption.UpdateEncryption"
    ]
    """<p> The type of encryption that will be used on the output associated with this entitlement. Allowable encryption types: static-key, speke.</p>"""
    entitlement_arn: "str"
    """<p> The Amazon Resource Name (ARN) of the entitlement that you want to update.</p>"""
    entitlement_status: NotRequired[
        "capo_mediaconnect.types.entitlement_status.EntitlementStatus"
    ]
    """<p> An indication of whether you want to enable the entitlement to allow access, or disable it to stop streaming content to the subscriber’s flow temporarily. If you don’t specify the <code>entitlementStatus</code> field in your request, MediaConnect leaves the value unchanged.</p>"""
    flow_arn: "capo_mediaconnect.types.flow_arn.FlowArn"
    """<p> The ARN of the flow that is associated with the entitlement that you want to update.</p>"""
    subscribers: NotRequired["capo_mediaconnect.types.__list_of_string.__listOfString"]
    """<p> The Amazon Web Services account IDs that you want to share your content with. The receiving accounts (subscribers) will be allowed to create their own flow using your content as the source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateFlowEntitlementRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "encryption" in value:
        import capo_mediaconnect.types.update_encryption

        out["encryption"] = capo_mediaconnect.types.update_encryption._serialize_json(
            value["encryption"]
        )
    if "entitlement_status" in value:
        import capo_mediaconnect.types.entitlement_status

        out["entitlementStatus"] = (
            capo_mediaconnect.types.entitlement_status._serialize_json(
                value["entitlement_status"]
            )
        )
    if "subscribers" in value:
        import capo_mediaconnect.types.__list_of_string

        out["subscribers"] = capo_mediaconnect.types.__list_of_string._serialize_json(
            value["subscribers"]
        )
    return out
