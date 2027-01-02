"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RolloutStageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.rollout_stage

RolloutStageList: TypeAlias = list["capo_amplifygen3.types.rollout_stage.RolloutStage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RolloutStageList:
    import capo_amplifygen3.types.rollout_stage

    out: RolloutStageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.rollout_stage._deserialize_json(item))
    return out
