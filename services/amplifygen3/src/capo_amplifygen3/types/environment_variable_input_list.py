"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableInputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_input

EnvironmentVariableInputList: TypeAlias = list[
    "capo_amplifygen3.types.environment_variable_input.EnvironmentVariableInput"
]


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentVariableInputList) -> list:
    import capo_amplifygen3.types.environment_variable_input

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.environment_variable_input.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> EnvironmentVariableInputList:
    import capo_amplifygen3.types.environment_variable_input

    out: EnvironmentVariableInputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.environment_variable_input.deserialize_json(item)
        )
    return out


def redact_sensitive(value: EnvironmentVariableInputList) -> list[Any]:
    import capo_amplifygen3.types.environment_variable_input

    return [
        capo_amplifygen3.types.environment_variable_input.redact_sensitive(item)
        for item in value
    ]
