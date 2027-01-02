"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#UsageQuantity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class UsageQuantity(TypedDict, closed=True):
    start_hour: NotRequired["datetime.datetime"]
    """<p> The start hour of the usage period. </p>"""
    unit: NotRequired["str"]
    """<p> The unit of measurement for the usage quantity. </p>"""
    amount: NotRequired["float"]
    """<p> The numeric value of the usage quantity. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UsageQuantity:
    out: UsageQuantity = {}  # type: ignore[typeddict-item]
    if data.get("startHour") is not None:
        import capo_bcm_pricing_calculator.types._prelude.timestamp

        out["start_hour"] = (
            capo_bcm_pricing_calculator.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["startHour"]
            )
        )
    if data.get("unit") is not None:
        out["unit"] = data["unit"]
    if data.get("amount") is not None:
        out["amount"] = float(data["amount"])
    return out
