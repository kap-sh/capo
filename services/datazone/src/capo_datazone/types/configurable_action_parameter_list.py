"""Generated from Smithy shape ``com.amazonaws.datazone#ConfigurableActionParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.configurable_action_parameter

ConfigurableActionParameterList: TypeAlias = list[
    "capo_datazone.types.configurable_action_parameter.ConfigurableActionParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurableActionParameterList:
    import capo_datazone.types.configurable_action_parameter

    out: ConfigurableActionParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.configurable_action_parameter._deserialize_json(item)
        )
    return out
