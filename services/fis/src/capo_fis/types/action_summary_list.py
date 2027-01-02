"""Generated from Smithy shape ``com.amazonaws.fis#ActionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.action_summary

ActionSummaryList: TypeAlias = list["capo_fis.types.action_summary.ActionSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionSummaryList:
    import capo_fis.types.action_summary

    out: ActionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.action_summary._deserialize_json(item))
    return out
