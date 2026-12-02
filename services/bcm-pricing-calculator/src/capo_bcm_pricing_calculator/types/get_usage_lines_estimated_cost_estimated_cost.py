"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostEstimatedCost``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.currency_code


class GetUsageLinesEstimatedCostEstimatedCost(TypedDict, closed=True):
    usage_amount: NotRequired["float"]
    """<p> The usage amount that was priced. </p>"""
    usage_unit: NotRequired["str"]
    """<p> The unit of the usage amount, for example <code>Hrs</code> or <code>GB-Mo</code>. </p>"""
    cost: NotRequired["float"]
    """<p> The estimated cost for the given usage amount. </p>"""
    currency: NotRequired[
        "capo_bcm_pricing_calculator.types.currency_code.CurrencyCode"
    ]
    """<p> The currency of the estimated cost. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostEstimatedCost) -> dict:
    out: dict = {}
    if "usage_amount" in value:
        out["usageAmount"] = (
            "NaN"
            if value["usage_amount"] != value["usage_amount"]
            else "Infinity"
            if value["usage_amount"] == float("inf")
            else "-Infinity"
            if value["usage_amount"] == float("-inf")
            else value["usage_amount"]
        )
    if "usage_unit" in value:
        out["usageUnit"] = value["usage_unit"]
    if "cost" in value:
        out["cost"] = (
            "NaN"
            if value["cost"] != value["cost"]
            else "Infinity"
            if value["cost"] == float("inf")
            else "-Infinity"
            if value["cost"] == float("-inf")
            else value["cost"]
        )
    if "currency" in value:
        import capo_bcm_pricing_calculator.types.currency_code

        out["currency"] = (
            capo_bcm_pricing_calculator.types.currency_code.serialize_aws_json_1_0(
                value["currency"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetUsageLinesEstimatedCostEstimatedCost:
    out: GetUsageLinesEstimatedCostEstimatedCost = {}  # type: ignore[typeddict-item]
    if data.get("usageAmount") is not None:
        out["usage_amount"] = float(data["usageAmount"])
    if data.get("usageUnit") is not None:
        out["usage_unit"] = data["usageUnit"]
    if data.get("cost") is not None:
        out["cost"] = float(data["cost"])
    if data.get("currency") is not None:
        import capo_bcm_pricing_calculator.types.currency_code

        out["currency"] = (
            capo_bcm_pricing_calculator.types.currency_code.deserialize_aws_json_1_0(
                data["currency"]
            )
        )
    return out
