"""Generated from Smithy shape ``com.amazonaws.osis#ChangeProgressStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.change_progress_status

ChangeProgressStatusList: TypeAlias = list[
    "capo_osis.types.change_progress_status.ChangeProgressStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChangeProgressStatusList:
    import capo_osis.types.change_progress_status

    out: ChangeProgressStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.change_progress_status._deserialize_json(item))
    return out
