"""Generated from Smithy shape ``com.amazonaws.appflow#TriggerTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.trigger_type

TriggerTypeList: TypeAlias = list["capo_appflow.types.trigger_type.TriggerType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TriggerTypeList:
    import capo_appflow.types.trigger_type

    out: TriggerTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.trigger_type._deserialize_json(item))
    return out
