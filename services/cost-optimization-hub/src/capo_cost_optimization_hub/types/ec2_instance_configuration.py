"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Ec2InstanceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.instance_configuration


class Ec2InstanceConfiguration(TypedDict, closed=True):
    instance: NotRequired[
        "capo_cost_optimization_hub.types.instance_configuration.InstanceConfiguration"
    ]
    """<p>Details about the instance.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Ec2InstanceConfiguration:
    out: Ec2InstanceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("instance") is not None:
        import capo_cost_optimization_hub.types.instance_configuration

        out["instance"] = (
            capo_cost_optimization_hub.types.instance_configuration._deserialize_aws_json_1_0(
                data["instance"]
            )
        )
    return out
