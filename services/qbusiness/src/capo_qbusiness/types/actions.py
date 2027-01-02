"""Generated from Smithy shape ``com.amazonaws.qbusiness#Actions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.action_summary

Actions: TypeAlias = list["capo_qbusiness.types.action_summary.ActionSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Actions:
    import capo_qbusiness.types.action_summary

    out: Actions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.action_summary._deserialize_json(item))
    return out
