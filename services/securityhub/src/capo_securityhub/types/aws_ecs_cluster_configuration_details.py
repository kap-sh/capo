"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsClusterConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ecs_cluster_configuration_execute_command_configuration_details


class AwsEcsClusterConfigurationDetails(TypedDict, closed=True):
    execute_command_configuration: NotRequired[
        "capo_securityhub.types.aws_ecs_cluster_configuration_execute_command_configuration_details.AwsEcsClusterConfigurationExecuteCommandConfigurationDetails"
    ]
    """<p>Contains the run command configuration for the cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsClusterConfigurationDetails) -> dict:
    out: dict = {}
    if "execute_command_configuration" in value:
        import capo_securityhub.types.aws_ecs_cluster_configuration_execute_command_configuration_details

        out["ExecuteCommandConfiguration"] = (
            capo_securityhub.types.aws_ecs_cluster_configuration_execute_command_configuration_details._serialize_json(
                value["execute_command_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsEcsClusterConfigurationDetails:
    out: AwsEcsClusterConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("ExecuteCommandConfiguration") is not None:
        import capo_securityhub.types.aws_ecs_cluster_configuration_execute_command_configuration_details

        out["execute_command_configuration"] = (
            capo_securityhub.types.aws_ecs_cluster_configuration_execute_command_configuration_details._deserialize_json(
                data["ExecuteCommandConfiguration"]
            )
        )
    return out
