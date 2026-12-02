"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ConfigurableActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.configurable_action

ConfigurableActionList: TypeAlias = list[
    "capo_rtbfabric.types.configurable_action.ConfigurableAction"
]


# --- restJson1 ser/de ---
def serialize_json(value: ConfigurableActionList) -> list:
    import capo_rtbfabric.types.configurable_action

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.configurable_action.serialize_json(item))
    return out


def deserialize_json(data: list) -> ConfigurableActionList:
    import capo_rtbfabric.types.configurable_action

    out: ConfigurableActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.configurable_action.deserialize_json(item))
    return out
