"""Generated from Smithy shape ``com.amazonaws.iotsitewise#EnvironmentVariablesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.environment_variable_name
    import capo_iotsitewise.types.environment_variable_value

EnvironmentVariablesMap: TypeAlias = dict[
    "capo_iotsitewise.types.environment_variable_name.EnvironmentVariableName",
    "capo_iotsitewise.types.environment_variable_value.EnvironmentVariableValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: EnvironmentVariablesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> EnvironmentVariablesMap:
    out: EnvironmentVariablesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
