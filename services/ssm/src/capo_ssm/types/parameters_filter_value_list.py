"""Generated from Smithy shape ``com.amazonaws.ssm#ParametersFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameters_filter_value

ParametersFilterValueList: TypeAlias = list[
    "capo_ssm.types.parameters_filter_value.ParametersFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParametersFilterValueList) -> list:
    return list(value)
