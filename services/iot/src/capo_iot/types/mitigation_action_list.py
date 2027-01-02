"""Generated from Smithy shape ``com.amazonaws.iot#MitigationActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action

MitigationActionList: TypeAlias = list[
    "capo_iot.types.mitigation_action.MitigationAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MitigationActionList:
    import capo_iot.types.mitigation_action

    out: MitigationActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.mitigation_action._deserialize_json(item))
    return out
