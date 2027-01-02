"""Generated from Smithy shape ``com.amazonaws.apprunner#RuntimeEnvironmentVariables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.runtime_environment_variables_key
    import capo_apprunner.types.runtime_environment_variables_value

RuntimeEnvironmentVariables: TypeAlias = dict[
    "capo_apprunner.types.runtime_environment_variables_key.RuntimeEnvironmentVariablesKey",
    "capo_apprunner.types.runtime_environment_variables_value.RuntimeEnvironmentVariablesValue",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: RuntimeEnvironmentVariables) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_0(data: dict) -> RuntimeEnvironmentVariables:
    out: RuntimeEnvironmentVariables = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
