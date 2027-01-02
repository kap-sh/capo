"""Generated from Smithy shape ``com.amazonaws.ssm#Parameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameter_name
    import capo_ssm.types.parameter_value_list

Parameters: TypeAlias = dict[
    "capo_ssm.types.parameter_name.ParameterName",
    "capo_ssm.types.parameter_value_list.ParameterValueList",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: Parameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_ssm.types.parameter_value_list

        out[key] = capo_ssm.types.parameter_value_list._serialize_aws_json_1_1(value)
    return out


def _deserialize_aws_json_1_1(data: dict) -> Parameters:
    out: Parameters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_ssm.types.parameter_value_list

        out[key] = capo_ssm.types.parameter_value_list._deserialize_aws_json_1_1(value)
    return out
