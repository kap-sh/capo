"""Generated from Smithy shape ``com.amazonaws.ecs#ClusterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.execute_command_configuration
    import capo_ecs.types.managed_storage_configuration


class ClusterConfiguration(TypedDict, closed=True):
    execute_command_configuration: NotRequired[
        "capo_ecs.types.execute_command_configuration.ExecuteCommandConfiguration"
    ]
    """<p>The details of the execute command configuration.</p>"""
    managed_storage_configuration: NotRequired[
        "capo_ecs.types.managed_storage_configuration.ManagedStorageConfiguration"
    ]
    """<p>The details of the managed storage configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterConfiguration) -> dict:
    out: dict = {}
    if "execute_command_configuration" in value:
        import capo_ecs.types.execute_command_configuration

        out["executeCommandConfiguration"] = (
            capo_ecs.types.execute_command_configuration._serialize_aws_json_1_1(
                value["execute_command_configuration"]
            )
        )
    if "managed_storage_configuration" in value:
        import capo_ecs.types.managed_storage_configuration

        out["managedStorageConfiguration"] = (
            capo_ecs.types.managed_storage_configuration._serialize_aws_json_1_1(
                value["managed_storage_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ClusterConfiguration:
    out: ClusterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("executeCommandConfiguration") is not None:
        import capo_ecs.types.execute_command_configuration

        out["execute_command_configuration"] = (
            capo_ecs.types.execute_command_configuration._deserialize_aws_json_1_1(
                data["executeCommandConfiguration"]
            )
        )
    if data.get("managedStorageConfiguration") is not None:
        import capo_ecs.types.managed_storage_configuration

        out["managed_storage_configuration"] = (
            capo_ecs.types.managed_storage_configuration._deserialize_aws_json_1_1(
                data["managedStorageConfiguration"]
            )
        )
    return out
