"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLContainerDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_container_definition

AutoMLContainerDefinitions: TypeAlias = list[
    "capo_sagemaker.types.auto_ml_container_definition.AutoMLContainerDefinition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AutoMLContainerDefinitions:
    import capo_sagemaker.types.auto_ml_container_definition

    out: AutoMLContainerDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.auto_ml_container_definition._deserialize_aws_json_1_1(
                item
            )
        )
    return out
