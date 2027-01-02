"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetSessionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_session_error

BatchGetSessionErrors: TypeAlias = list[
    "capo_deadline.types.batch_get_session_error.BatchGetSessionError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetSessionErrors:
    import capo_deadline.types.batch_get_session_error

    out: BatchGetSessionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_session_error._deserialize_json(item))
    return out
