"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetSessionActionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_session_action_error

BatchGetSessionActionErrors: TypeAlias = list[
    "capo_deadline.types.batch_get_session_action_error.BatchGetSessionActionError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetSessionActionErrors:
    import capo_deadline.types.batch_get_session_action_error

    out: BatchGetSessionActionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.batch_get_session_action_error._deserialize_json(item)
        )
    return out
