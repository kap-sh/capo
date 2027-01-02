"""Generated from Smithy shape ``com.amazonaws.sagemaker#LineageEntityParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string_parameter_value

LineageEntityParameters: TypeAlias = dict[
    "capo_sagemaker.types.string_parameter_value.StringParameterValue",
    "capo_sagemaker.types.string_parameter_value.StringParameterValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: LineageEntityParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> LineageEntityParameters:
    out: LineageEntityParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
