"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageContainerDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_container_definition

ModelPackageContainerDefinitionList: TypeAlias = list[
    "capo_sagemaker.types.model_package_container_definition.ModelPackageContainerDefinition"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelPackageContainerDefinitionList) -> list:
    import capo_sagemaker.types.model_package_container_definition

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.model_package_container_definition._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ModelPackageContainerDefinitionList:
    import capo_sagemaker.types.model_package_container_definition

    out: ModelPackageContainerDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_package_container_definition._deserialize_aws_json_1_1(
                item
            )
        )
    return out
