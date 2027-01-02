"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#ActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_runtime.types.predicted_action

ActionList: TypeAlias = list[
    "capo_personalize_runtime.types.predicted_action.PredictedAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionList:
    import capo_personalize_runtime.types.predicted_action

    out: ActionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize_runtime.types.predicted_action._deserialize_json(item)
        )
    return out
