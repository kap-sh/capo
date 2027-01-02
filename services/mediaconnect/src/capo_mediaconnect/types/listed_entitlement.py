"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedEntitlement``."""

from typing_extensions import NotRequired, TypedDict


class ListedEntitlement(TypedDict, closed=True):
    data_transfer_subscriber_fee_percent: NotRequired["int"]
    """<p> Percentage from 0-100 of the data transfer cost to be billed to the subscriber.</p>"""
    entitlement_arn: NotRequired["str"]
    """<p> The ARN of the entitlement.</p>"""
    entitlement_name: NotRequired["str"]
    """<p> The name of the entitlement.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListedEntitlement:
    out: ListedEntitlement = {}  # type: ignore[typeddict-item]
    if data.get("dataTransferSubscriberFeePercent") is not None:
        out["data_transfer_subscriber_fee_percent"] = data[
            "dataTransferSubscriberFeePercent"
        ]
    if data.get("entitlementArn") is not None:
        out["entitlement_arn"] = data["entitlementArn"]
    if data.get("entitlementName") is not None:
        out["entitlement_name"] = data["entitlementName"]
    return out
