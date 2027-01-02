"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#EnvironmentVariableMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_lambda_microvms.types.environment_variable_key
    import capo_lambda_microvms.types.environment_variable_value

EnvironmentVariableMap: TypeAlias = dict[
    "capo_lambda_microvms.types.environment_variable_key.EnvironmentVariableKey",
    "capo_lambda_microvms.types.environment_variable_value.EnvironmentVariableValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: EnvironmentVariableMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> EnvironmentVariableMap:
    out: EnvironmentVariableMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


def _redact_sensitive(value: EnvironmentVariableMap) -> dict[str, Any]:
    return dict.fromkeys(value, "*** Sensitive Data Redacted ***")
