"""Generated from Smithy shape ``com.amazonaws.osis#ChangeProgressStageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.change_progress_stage

ChangeProgressStageList: TypeAlias = list[
    "capo_osis.types.change_progress_stage.ChangeProgressStage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeProgressStageList:
    import capo_osis.types.change_progress_stage

    out: ChangeProgressStageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.change_progress_stage._deserialize_json(item))
    return out
