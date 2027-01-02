"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#AuroraDbClusterStorage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.aurora_db_cluster_storage_configuration
    import capo_cost_optimization_hub.types.resource_cost_calculation


class AuroraDbClusterStorage(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_cost_optimization_hub.types.aurora_db_cluster_storage_configuration.AuroraDbClusterStorageConfiguration"
    ]
    """<p>The Aurora DB cluster storage configuration used for recommendations.</p>"""
    cost_calculation: NotRequired[
        "capo_cost_optimization_hub.types.resource_cost_calculation.ResourceCostCalculation"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AuroraDbClusterStorage:
    out: AuroraDbClusterStorage = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_cost_optimization_hub.types.aurora_db_cluster_storage_configuration

        out["configuration"] = (
            capo_cost_optimization_hub.types.aurora_db_cluster_storage_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    if data.get("costCalculation") is not None:
        import capo_cost_optimization_hub.types.resource_cost_calculation

        out["cost_calculation"] = (
            capo_cost_optimization_hub.types.resource_cost_calculation._deserialize_aws_json_1_0(
                data["costCalculation"]
            )
        )
    return out
