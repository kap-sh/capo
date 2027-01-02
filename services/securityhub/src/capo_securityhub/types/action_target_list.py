"""Generated from Smithy shape ``com.amazonaws.securityhub#ActionTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.action_target

ActionTargetList: TypeAlias = list["capo_securityhub.types.action_target.ActionTarget"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionTargetList:
    import capo_securityhub.types.action_target

    out: ActionTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.action_target._deserialize_json(item))
    return out
