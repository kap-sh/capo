"""Generated from Smithy shape ``com.amazonaws.sagemaker#CategoricalParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.categorical_parameter

CategoricalParameters: TypeAlias = list[
    "capo_sagemaker.types.categorical_parameter.CategoricalParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CategoricalParameters) -> list:
    import capo_sagemaker.types.categorical_parameter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.categorical_parameter._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> CategoricalParameters:
    import capo_sagemaker.types.categorical_parameter

    out: CategoricalParameters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.categorical_parameter._deserialize_aws_json_1_1(item)
        )
    return out
