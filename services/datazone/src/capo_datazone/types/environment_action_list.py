"""Generated from Smithy shape ``com.amazonaws.datazone#EnvironmentActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.configurable_environment_action

EnvironmentActionList: TypeAlias = list[
    "capo_datazone.types.configurable_environment_action.ConfigurableEnvironmentAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentActionList:
    import capo_datazone.types.configurable_environment_action

    out: EnvironmentActionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.configurable_environment_action._deserialize_json(item)
        )
    return out
