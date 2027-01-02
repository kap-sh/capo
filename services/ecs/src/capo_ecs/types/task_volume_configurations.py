"""Generated from Smithy shape ``com.amazonaws.ecs#TaskVolumeConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.task_volume_configuration

TaskVolumeConfigurations: TypeAlias = list[
    "capo_ecs.types.task_volume_configuration.TaskVolumeConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskVolumeConfigurations) -> list:
    import capo_ecs.types.task_volume_configuration

    out: list = []
    for item in value:
        out.append(
            capo_ecs.types.task_volume_configuration._serialize_aws_json_1_1(item)
        )
    return out
