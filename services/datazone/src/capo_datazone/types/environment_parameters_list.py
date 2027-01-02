"""Generated from Smithy shape ``com.amazonaws.datazone#EnvironmentParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.environment_parameter

EnvironmentParametersList: TypeAlias = list[
    "capo_datazone.types.environment_parameter.EnvironmentParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentParametersList) -> list:
    import capo_datazone.types.environment_parameter

    out: list = []
    for item in value:
        out.append(capo_datazone.types.environment_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EnvironmentParametersList:
    import capo_datazone.types.environment_parameter

    out: EnvironmentParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.environment_parameter._deserialize_json(item))
    return out
