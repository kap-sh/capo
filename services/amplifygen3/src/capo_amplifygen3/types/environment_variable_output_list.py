"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableOutputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_output

EnvironmentVariableOutputList: TypeAlias = list[
    "capo_amplifygen3.types.environment_variable_output.EnvironmentVariableOutput"
]


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentVariableOutputList) -> list:
    import capo_amplifygen3.types.environment_variable_output

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.environment_variable_output.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> EnvironmentVariableOutputList:
    import capo_amplifygen3.types.environment_variable_output

    out: EnvironmentVariableOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.environment_variable_output.deserialize_json(item)
        )
    return out


def redact_sensitive(value: EnvironmentVariableOutputList) -> list[Any]:
    import capo_amplifygen3.types.environment_variable_output

    return [
        capo_amplifygen3.types.environment_variable_output.redact_sensitive(item)
        for item in value
    ]
