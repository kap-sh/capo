"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContainerEntrypoint``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.container_entrypoint_string

ContainerEntrypoint: TypeAlias = list[
    "capo_sagemaker.types.container_entrypoint_string.ContainerEntrypointString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainerEntrypoint) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ContainerEntrypoint:
    return [item for item in data if item is not None]
