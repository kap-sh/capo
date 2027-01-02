"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ConfigurableActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.configurable_action

ConfigurableActionList: TypeAlias = list[
    "capo_rtbfabric.types.configurable_action.ConfigurableAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurableActionList:
    import capo_rtbfabric.types.configurable_action

    out: ConfigurableActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.configurable_action._deserialize_json(item))
    return out
