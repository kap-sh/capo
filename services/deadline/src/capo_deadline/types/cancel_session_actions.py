"""Generated from Smithy shape ``com.amazonaws.deadline#CancelSessionActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.session_action_id_list
    import capo_deadline.types.session_id

CancelSessionActions: TypeAlias = dict[
    "capo_deadline.types.session_id.SessionId",
    "capo_deadline.types.session_action_id_list.SessionActionIdList",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelSessionActions:
    out: CancelSessionActions = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_deadline.types.session_action_id_list

        out[key] = capo_deadline.types.session_action_id_list._deserialize_json(value)
    return out
