"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#UsageQuantityResult``."""

from typing_extensions import NotRequired, TypedDict


class UsageQuantityResult(TypedDict, closed=True):
    amount: NotRequired["float"]
    """<p> The numeric value of the usage quantity result. </p>"""
    unit: NotRequired["str"]
    """<p> The unit of measurement for the usage quantity result. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UsageQuantityResult:
    out: UsageQuantityResult = {}  # type: ignore[typeddict-item]
    if data.get("amount") is not None:
        out["amount"] = float(data["amount"])
    if data.get("unit") is not None:
        out["unit"] = data["unit"]
    return out
