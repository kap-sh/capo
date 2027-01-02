"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetSessionItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_session_item

BatchGetSessionItems: TypeAlias = list[
    "capo_deadline.types.batch_get_session_item.BatchGetSessionItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetSessionItems:
    import capo_deadline.types.batch_get_session_item

    out: BatchGetSessionItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_session_item._deserialize_json(item))
    return out
