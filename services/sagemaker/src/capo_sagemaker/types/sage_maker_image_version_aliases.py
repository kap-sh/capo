"""Generated from Smithy shape ``com.amazonaws.sagemaker#SageMakerImageVersionAliases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.sage_maker_image_version_alias

SageMakerImageVersionAliases: TypeAlias = list[
    "capo_sagemaker.types.sage_maker_image_version_alias.SageMakerImageVersionAlias"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SageMakerImageVersionAliases) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SageMakerImageVersionAliases:
    return [item for item in data if item is not None]
