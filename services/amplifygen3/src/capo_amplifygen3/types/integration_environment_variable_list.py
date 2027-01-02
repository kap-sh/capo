"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationEnvironmentVariableList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_environment_variable

IntegrationEnvironmentVariableList: TypeAlias = list[
    "capo_amplifygen3.types.integration_environment_variable.IntegrationEnvironmentVariable"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationEnvironmentVariableList:
    import capo_amplifygen3.types.integration_environment_variable

    out: IntegrationEnvironmentVariableList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.integration_environment_variable._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: IntegrationEnvironmentVariableList) -> list[Any]:
    import capo_amplifygen3.types.integration_environment_variable

    return [
        capo_amplifygen3.types.integration_environment_variable._redact_sensitive(item)
        for item in value
    ]
