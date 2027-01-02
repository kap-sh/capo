"""Generated from Smithy shape ``com.amazonaws.sagemaker#ParameterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.parameter_value

ParameterValues: TypeAlias = list["capo_sagemaker.types.parameter_value.ParameterValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterValues) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ParameterValues:
    return [item for item in data if item is not None]
