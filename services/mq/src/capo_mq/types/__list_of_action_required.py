"""Generated from Smithy shape ``com.amazonaws.mq#__listOfActionRequired``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.action_required

__listOfActionRequired: TypeAlias = list["capo_mq.types.action_required.ActionRequired"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfActionRequired:
    import capo_mq.types.action_required

    out: __listOfActionRequired = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.action_required._deserialize_json(item))
    return out
