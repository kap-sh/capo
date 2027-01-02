"""Generated from Smithy shape ``com.amazonaws.sagemaker#CollectionConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.collection_configuration

CollectionConfigurations: TypeAlias = list[
    "capo_sagemaker.types.collection_configuration.CollectionConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CollectionConfigurations) -> list:
    import capo_sagemaker.types.collection_configuration

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.collection_configuration._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> CollectionConfigurations:
    import capo_sagemaker.types.collection_configuration

    out: CollectionConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.collection_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
