"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#Datapoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.datapoint

Datapoints: TypeAlias = list["capo_auto_scaling_plans.types.datapoint.Datapoint"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Datapoints:
    import capo_auto_scaling_plans.types.datapoint

    out: Datapoints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auto_scaling_plans.types.datapoint._deserialize_aws_json_1_1(item)
        )
    return out
