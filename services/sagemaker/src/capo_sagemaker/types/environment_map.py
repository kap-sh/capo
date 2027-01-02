"""Generated from Smithy shape ``com.amazonaws.sagemaker#EnvironmentMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.environment_key
    import capo_sagemaker.types.environment_value

EnvironmentMap: TypeAlias = dict[
    "capo_sagemaker.types.environment_key.EnvironmentKey",
    "capo_sagemaker.types.environment_value.EnvironmentValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: EnvironmentMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> EnvironmentMap:
    out: EnvironmentMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
