"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProfilingParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.config_key
    import capo_sagemaker.types.config_value

ProfilingParameters: TypeAlias = dict[
    "capo_sagemaker.types.config_key.ConfigKey",
    "capo_sagemaker.types.config_value.ConfigValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ProfilingParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> ProfilingParameters:
    out: ProfilingParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
