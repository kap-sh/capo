"""Generated from Smithy shape ``com.amazonaws.ssm#ParameterLabelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameter_label

ParameterLabelList: TypeAlias = list["capo_ssm.types.parameter_label.ParameterLabel"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterLabelList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ParameterLabelList:
    return [item for item in data if item is not None]
