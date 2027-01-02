"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContinuousParameterRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.continuous_parameter_range

ContinuousParameterRanges: TypeAlias = list[
    "capo_sagemaker.types.continuous_parameter_range.ContinuousParameterRange"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContinuousParameterRanges) -> list:
    import capo_sagemaker.types.continuous_parameter_range

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.continuous_parameter_range._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ContinuousParameterRanges:
    import capo_sagemaker.types.continuous_parameter_range

    out: ContinuousParameterRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.continuous_parameter_range._deserialize_aws_json_1_1(
                item
            )
        )
    return out
