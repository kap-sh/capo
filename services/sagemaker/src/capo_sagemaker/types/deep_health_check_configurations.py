"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeepHealthCheckConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.instance_group_health_check_configuration

DeepHealthCheckConfigurations: TypeAlias = list[
    "capo_sagemaker.types.instance_group_health_check_configuration.InstanceGroupHealthCheckConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeepHealthCheckConfigurations) -> list:
    import capo_sagemaker.types.instance_group_health_check_configuration

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.instance_group_health_check_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DeepHealthCheckConfigurations:
    import capo_sagemaker.types.instance_group_health_check_configuration

    out: DeepHealthCheckConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.instance_group_health_check_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
