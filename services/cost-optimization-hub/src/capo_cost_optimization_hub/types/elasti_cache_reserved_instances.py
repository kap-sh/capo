"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ElastiCacheReservedInstances``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.elasti_cache_reserved_instances_configuration
    import capo_cost_optimization_hub.types.reserved_instances_cost_calculation


class ElastiCacheReservedInstances(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_cost_optimization_hub.types.elasti_cache_reserved_instances_configuration.ElastiCacheReservedInstancesConfiguration"
    ]
    """<p>The ElastiCache reserved instances configuration used for recommendations.</p>"""
    cost_calculation: NotRequired[
        "capo_cost_optimization_hub.types.reserved_instances_cost_calculation.ReservedInstancesCostCalculation"
    ]
    """<p>Cost impact of the purchase recommendation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ElastiCacheReservedInstances:
    out: ElastiCacheReservedInstances = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_cost_optimization_hub.types.elasti_cache_reserved_instances_configuration

        out["configuration"] = (
            capo_cost_optimization_hub.types.elasti_cache_reserved_instances_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    if data.get("costCalculation") is not None:
        import capo_cost_optimization_hub.types.reserved_instances_cost_calculation

        out["cost_calculation"] = (
            capo_cost_optimization_hub.types.reserved_instances_cost_calculation._deserialize_aws_json_1_0(
                data["costCalculation"]
            )
        )
    return out
