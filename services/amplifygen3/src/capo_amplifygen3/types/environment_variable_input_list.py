"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableInputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_input

EnvironmentVariableInputList: TypeAlias = list[
    "capo_amplifygen3.types.environment_variable_input.EnvironmentVariableInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentVariableInputList) -> list:
    import capo_amplifygen3.types.environment_variable_input

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.environment_variable_input._serialize_json(item)
        )
    return out


def _redact_sensitive(value: EnvironmentVariableInputList) -> list[Any]:
    import capo_amplifygen3.types.environment_variable_input

    return [
        capo_amplifygen3.types.environment_variable_input._redact_sensitive(item)
        for item in value
    ]
