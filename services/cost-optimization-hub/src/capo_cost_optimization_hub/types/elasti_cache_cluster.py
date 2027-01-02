"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ElastiCacheCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.resource_cost_calculation


class ElastiCacheCluster(TypedDict, closed=True):
    cost_calculation: NotRequired[
        "capo_cost_optimization_hub.types.resource_cost_calculation.ResourceCostCalculation"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ElastiCacheCluster:
    out: ElastiCacheCluster = {}  # type: ignore[typeddict-item]
    if data.get("costCalculation") is not None:
        import capo_cost_optimization_hub.types.resource_cost_calculation

        out["cost_calculation"] = (
            capo_cost_optimization_hub.types.resource_cost_calculation._deserialize_aws_json_1_0(
                data["costCalculation"]
            )
        )
    return out
