"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationEnvironmentVariableInputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_environment_variable_input

IntegrationEnvironmentVariableInputList: TypeAlias = list[
    "capo_amplifygen3.types.integration_environment_variable_input.IntegrationEnvironmentVariableInput"
]


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationEnvironmentVariableInputList) -> list:
    import capo_amplifygen3.types.integration_environment_variable_input

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.integration_environment_variable_input.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> IntegrationEnvironmentVariableInputList:
    import capo_amplifygen3.types.integration_environment_variable_input

    out: IntegrationEnvironmentVariableInputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.integration_environment_variable_input.deserialize_json(
                item
            )
        )
    return out


def redact_sensitive(value: IntegrationEnvironmentVariableInputList) -> list[Any]:
    import capo_amplifygen3.types.integration_environment_variable_input

    return [
        capo_amplifygen3.types.integration_environment_variable_input.redact_sensitive(
            item
        )
        for item in value
    ]
