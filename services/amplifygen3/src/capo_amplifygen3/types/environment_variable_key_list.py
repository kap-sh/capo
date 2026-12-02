"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_key

EnvironmentVariableKeyList: TypeAlias = list[
    "capo_amplifygen3.types.environment_variable_key.EnvironmentVariableKey"
]


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentVariableKeyList) -> list:
    return list(value)


def deserialize_json(data: list) -> EnvironmentVariableKeyList:
    return [item for item in data if item is not None]
