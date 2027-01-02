"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Entitlement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_string
    import capo_mediaconnect.types.encryption
    import capo_mediaconnect.types.entitlement_status


class Entitlement(TypedDict, closed=True):
    data_transfer_subscriber_fee_percent: NotRequired["int"]
    """<p> Percentage from 0-100 of the data transfer cost to be billed to the subscriber.</p>"""
    description: NotRequired["str"]
    """<p> A description of the entitlement.</p>"""
    encryption: NotRequired["capo_mediaconnect.types.encryption.Encryption"]
    """<p> The type of encryption that will be used on the output that is associated with this entitlement.</p>"""
    entitlement_arn: NotRequired["str"]
    """<p> The ARN of the entitlement. </p>"""
    entitlement_status: NotRequired[
        "capo_mediaconnect.types.entitlement_status.EntitlementStatus"
    ]
    """<p> An indication of whether the entitlement is enabled. </p>"""
    name: NotRequired["str"]
    """<p> The name of the entitlement. </p>"""
    subscribers: NotRequired["capo_mediaconnect.types.__list_of_string.__listOfString"]
    """<p> The Amazon Web Services account IDs that you want to share your content with. The receiving accounts (subscribers) will be allowed to create their own flow using your content as the source. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Entitlement:
    out: Entitlement = {}  # type: ignore[typeddict-item]
    if data.get("dataTransferSubscriberFeePercent") is not None:
        out["data_transfer_subscriber_fee_percent"] = data[
            "dataTransferSubscriberFeePercent"
        ]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("encryption") is not None:
        import capo_mediaconnect.types.encryption

        out["encryption"] = capo_mediaconnect.types.encryption._deserialize_json(
            data["encryption"]
        )
    if data.get("entitlementArn") is not None:
        out["entitlement_arn"] = data["entitlementArn"]
    if data.get("entitlementStatus") is not None:
        import capo_mediaconnect.types.entitlement_status

        out["entitlement_status"] = (
            capo_mediaconnect.types.entitlement_status._deserialize_json(
                data["entitlementStatus"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("subscribers") is not None:
        import capo_mediaconnect.types.__list_of_string

        out["subscribers"] = capo_mediaconnect.types.__list_of_string._deserialize_json(
            data["subscribers"]
        )
    return out
