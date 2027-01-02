"""Generated from Smithy shape ``com.amazonaws.billingconductor#BillingGroupCostReportElement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.aws_cost
    import capo_billingconductor.types.billing_group_arn
    import capo_billingconductor.types.currency
    import capo_billingconductor.types.margin
    import capo_billingconductor.types.margin_percentage
    import capo_billingconductor.types.proforma_cost


class BillingGroupCostReportElement(TypedDict, closed=True):
    arn: NotRequired["capo_billingconductor.types.billing_group_arn.BillingGroupArn"]
    """<p>The Amazon Resource Name (ARN) of a billing group.</p>"""
    aws_cost: NotRequired["capo_billingconductor.types.aws_cost.AWSCost"]
    """<p>The actual Amazon Web Services charges for the billing group.</p>"""
    proforma_cost: NotRequired["capo_billingconductor.types.proforma_cost.ProformaCost"]
    """<p>The hypothetical Amazon Web Services charges based on the associated pricing plan of a billing group.</p>"""
    margin: NotRequired["capo_billingconductor.types.margin.Margin"]
    """<p>The billing group margin.</p>"""
    margin_percentage: NotRequired[
        "capo_billingconductor.types.margin_percentage.MarginPercentage"
    ]
    """<p>The percentage of billing group margin.</p>"""
    currency: NotRequired["capo_billingconductor.types.currency.Currency"]
    """<p>The displayed currency.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BillingGroupCostReportElement:
    out: BillingGroupCostReportElement = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AWSCost") is not None:
        out["aws_cost"] = data["AWSCost"]
    if data.get("ProformaCost") is not None:
        out["proforma_cost"] = data["ProformaCost"]
    if data.get("Margin") is not None:
        out["margin"] = data["Margin"]
    if data.get("MarginPercentage") is not None:
        out["margin_percentage"] = data["MarginPercentage"]
    if data.get("Currency") is not None:
        out["currency"] = data["Currency"]
    return out
