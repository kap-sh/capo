"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#CostDifference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.cost_amount


class CostDifference(TypedDict, closed=True):
    historical_cost: NotRequired[
        "capo_bcm_pricing_calculator.types.cost_amount.CostAmount"
    ]
    """<p> The historical cost amount. </p>"""
    estimated_cost: NotRequired[
        "capo_bcm_pricing_calculator.types.cost_amount.CostAmount"
    ]
    """<p> The estimated cost amount. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CostDifference:
    out: CostDifference = {}  # type: ignore[typeddict-item]
    if data.get("historicalCost") is not None:
        import capo_bcm_pricing_calculator.types.cost_amount

        out["historical_cost"] = (
            capo_bcm_pricing_calculator.types.cost_amount._deserialize_aws_json_1_0(
                data["historicalCost"]
            )
        )
    if data.get("estimatedCost") is not None:
        import capo_bcm_pricing_calculator.types.cost_amount

        out["estimated_cost"] = (
            capo_bcm_pricing_calculator.types.cost_amount._deserialize_aws_json_1_0(
                data["estimatedCost"]
            )
        )
    return out
