"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingContainerArguments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.training_container_argument

TrainingContainerArguments: TypeAlias = list[
    "capo_sagemaker.types.training_container_argument.TrainingContainerArgument"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingContainerArguments) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> TrainingContainerArguments:
    return [item for item in data if item is not None]
