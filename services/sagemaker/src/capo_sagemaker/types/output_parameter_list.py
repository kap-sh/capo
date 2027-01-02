"""Generated from Smithy shape ``com.amazonaws.sagemaker#OutputParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.output_parameter

OutputParameterList: TypeAlias = list[
    "capo_sagemaker.types.output_parameter.OutputParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OutputParameterList) -> list:
    import capo_sagemaker.types.output_parameter

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.output_parameter._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> OutputParameterList:
    import capo_sagemaker.types.output_parameter

    out: OutputParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.output_parameter._deserialize_aws_json_1_1(item)
        )
    return out
