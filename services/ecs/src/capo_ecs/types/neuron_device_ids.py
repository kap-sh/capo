"""Generated from Smithy shape ``com.amazonaws.ecs#NeuronDeviceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.string

NeuronDeviceIds: TypeAlias = list["capo_ecs.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NeuronDeviceIds:
    return [item for item in data if item is not None]
