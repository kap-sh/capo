"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationEnvironmentVariableKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_key

IntegrationEnvironmentVariableKeyList: TypeAlias = list[
    "capo_amplifygen3.types.environment_variable_key.EnvironmentVariableKey"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntegrationEnvironmentVariableKeyList) -> list:
    return list(value)
