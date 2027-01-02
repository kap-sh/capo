"""Generated from Smithy shape ``com.amazonaws.rtbfabric#SelectedActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.configurable_action

SelectedActionList: TypeAlias = list[
    "capo_rtbfabric.types.configurable_action.ConfigurableAction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SelectedActionList) -> list:
    import capo_rtbfabric.types.configurable_action

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.configurable_action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SelectedActionList:
    import capo_rtbfabric.types.configurable_action

    out: SelectedActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.configurable_action._deserialize_json(item))
    return out
