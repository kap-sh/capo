"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Ec2Instance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.ec2_instance_configuration
    import capo_cost_optimization_hub.types.resource_cost_calculation


class Ec2Instance(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_cost_optimization_hub.types.ec2_instance_configuration.Ec2InstanceConfiguration"
    ]
    """<p>The EC2 instance configuration used for recommendations.</p>"""
    cost_calculation: NotRequired[
        "capo_cost_optimization_hub.types.resource_cost_calculation.ResourceCostCalculation"
    ]
    """<p>Cost impact of the recommendation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Ec2Instance:
    out: Ec2Instance = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_cost_optimization_hub.types.ec2_instance_configuration

        out["configuration"] = (
            capo_cost_optimization_hub.types.ec2_instance_configuration._deserialize_aws_json_1_0(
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
