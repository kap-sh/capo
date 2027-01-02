"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#UnusedActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.unused_action

UnusedActionList: TypeAlias = list[
    "capo_accessanalyzer.types.unused_action.UnusedAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnusedActionList:
    import capo_accessanalyzer.types.unused_action

    out: UnusedActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.unused_action._deserialize_json(item))
    return out
