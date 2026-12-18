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
def serialize_json(value: UpdateFlowEntitlementRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "encryption" in value:
        import capo_mediaconnect.types.update_encryption

        out["encryption"] = capo_mediaconnect.types.update_encryption.serialize_json(
            value["encryption"]
        )
    if "entitlement_status" in value:
        import capo_mediaconnect.types.entitlement_status

        out["entitlementStatus"] = (
            capo_mediaconnect.types.entitlement_status.serialize_json(
                value["entitlement_status"]
            )
        )
    if "subscribers" in value:
        import capo_mediaconnect.types.__list_of_string

        out["subscribers"] = capo_mediaconnect.types.__list_of_string.serialize_json(
            value["subscribers"]
        )
    return out


def deserialize_json(data: dict) -> UpdateFlowEntitlementRequest:
    out: UpdateFlowEntitlementRequest = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("encryption") is not None:
        import capo_mediaconnect.types.update_encryption

        out["encryption"] = capo_mediaconnect.types.update_encryption.deserialize_json(
            data["encryption"]
        )
    if data.get("EntitlementArn") is not None:
        out["entitlement_arn"] = data["EntitlementArn"]
    else:
        out["entitlement_arn"] = ""
    if data.get("entitlementStatus") is not None:
        import capo_mediaconnect.types.entitlement_status

        out["entitlement_status"] = (
            capo_mediaconnect.types.entitlement_status.deserialize_json(
                data["entitlementStatus"]
            )
        )
    if data.get("FlowArn") is not None:
        out["flow_arn"] = data["FlowArn"]
    else:
        out["flow_arn"] = ""
    if data.get("subscribers") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["subscribers"] = capo_mediaconnect.types.__list_of_string.deserialize_json(
            data["subscribers"]
        )
    return out
