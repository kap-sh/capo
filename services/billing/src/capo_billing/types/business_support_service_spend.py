"""Generated from Smithy shape ``com.amazonaws.billing#BusinessSupportServiceSpend``."""

from typing_extensions import NotRequired, TypedDict


class BusinessSupportServiceSpend(TypedDict, closed=True):
    contributing_service: "str"
    """<p>The name of the Amazon Web Services service contributing to the Support-eligible spend.</p>"""
    item_type: "str"
    """<p>The type of the line item. Valid values: <code>Usage</code>.</p>"""
    description: NotRequired["str"]
    """<p>A human-readable description of the service spend entry.</p>"""
    charge_amount: "str"
    """<p>The Support-eligible spend amount for this service.</p>"""
    currency: "str"
    """<p>The ISO 4217 currency code for the charge amount (for example, <code>USD</code>).</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BusinessSupportServiceSpend:
    out: BusinessSupportServiceSpend = {}  # type: ignore[typeddict-item]
    if data.get("contributingService") is not None:
        out["contributing_service"] = data["contributingService"]
    else:
        out["contributing_service"] = ""
    if data.get("itemType") is not None:
        out["item_type"] = data["itemType"]
    else:
        out["item_type"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("chargeAmount") is not None:
        out["charge_amount"] = data["chargeAmount"]
    else:
        out["charge_amount"] = ""
    if data.get("currency") is not None:
        out["currency"] = data["currency"]
    else:
        out["currency"] = ""
    return out
