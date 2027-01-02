"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#CostAmount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.currency_code


class CostAmount(TypedDict, closed=True):
    amount: NotRequired["float"]
    """<p> The numeric value of the cost. </p>"""
    currency: NotRequired[
        "capo_bcm_pricing_calculator.types.currency_code.CurrencyCode"
    ]
    """<p> The currency code for the cost amount. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CostAmount:
    out: CostAmount = {}  # type: ignore[typeddict-item]
    if data.get("amount") is not None:
        out["amount"] = float(data["amount"])
    if data.get("currency") is not None:
        import capo_bcm_pricing_calculator.types.currency_code

        out["currency"] = (
            capo_bcm_pricing_calculator.types.currency_code._deserialize_aws_json_1_0(
                data["currency"]
            )
        )
    return out
