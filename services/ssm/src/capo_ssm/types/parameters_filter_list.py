"""Generated from Smithy shape ``com.amazonaws.ssm#ParametersFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameters_filter

ParametersFilterList: TypeAlias = list[
    "capo_ssm.types.parameters_filter.ParametersFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParametersFilterList) -> list:
    import capo_ssm.types.parameters_filter

    out: list = []
    for item in value:
        out.append(capo_ssm.types.parameters_filter._serialize_aws_json_1_1(item))
    return out
