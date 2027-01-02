"""Generated from Smithy shape ``com.amazonaws.deadline#QueueIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.queue_id

QueueIds: TypeAlias = list["capo_deadline.types.queue_id.QueueId"]


# --- restJson1 ser/de ---
def _serialize_json(value: QueueIds) -> list:
    return list(value)
