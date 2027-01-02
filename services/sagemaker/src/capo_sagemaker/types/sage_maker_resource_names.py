"""Generated from Smithy shape ``com.amazonaws.sagemaker#SageMakerResourceNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.sage_maker_resource_name

SageMakerResourceNames: TypeAlias = list[
    "capo_sagemaker.types.sage_maker_resource_name.SageMakerResourceName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SageMakerResourceNames) -> list:
    import capo_sagemaker.types.sage_maker_resource_name

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.sage_maker_resource_name._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SageMakerResourceNames:
    import capo_sagemaker.types.sage_maker_resource_name

    out: SageMakerResourceNames = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.sage_maker_resource_name._deserialize_aws_json_1_1(
                item
            )
        )
    return out
