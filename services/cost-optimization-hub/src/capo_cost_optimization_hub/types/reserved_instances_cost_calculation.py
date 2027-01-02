"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ReservedInstancesCostCalculation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.reserved_instances_pricing


class ReservedInstancesCostCalculation(TypedDict, closed=True):
    pricing: NotRequired[
        "capo_cost_optimization_hub.types.reserved_instances_pricing.ReservedInstancesPricing"
    ]
    """<p>Pricing details of the purchase recommendation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReservedInstancesCostCalculation:
    out: ReservedInstancesCostCalculation = {}  # type: ignore[typeddict-item]
    if data.get("pricing") is not None:
        import capo_cost_optimization_hub.types.reserved_instances_pricing

        out["pricing"] = (
            capo_cost_optimization_hub.types.reserved_instances_pricing._deserialize_aws_json_1_0(
                data["pricing"]
            )
        )
    return out
