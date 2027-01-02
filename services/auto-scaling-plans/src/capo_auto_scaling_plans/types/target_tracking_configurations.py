"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#TargetTrackingConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.target_tracking_configuration

TargetTrackingConfigurations: TypeAlias = list[
    "capo_auto_scaling_plans.types.target_tracking_configuration.TargetTrackingConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetTrackingConfigurations) -> list:
    import capo_auto_scaling_plans.types.target_tracking_configuration

    out: list = []
    for item in value:
        out.append(
            capo_auto_scaling_plans.types.target_tracking_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TargetTrackingConfigurations:
    import capo_auto_scaling_plans.types.target_tracking_configuration

    out: TargetTrackingConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auto_scaling_plans.types.target_tracking_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
