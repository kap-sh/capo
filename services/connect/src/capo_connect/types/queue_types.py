"""Generated from Smithy shape ``com.amazonaws.connect#QueueTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.queue_type

QueueTypes: TypeAlias = list["capo_connect.types.queue_type.QueueType"]


# --- restJson1 ser/de ---
def _serialize_json(value: QueueTypes) -> list:
    import capo_connect.types.queue_type

    out: list = []
    for item in value:
        out.append(capo_connect.types.queue_type._serialize_json(item))
    return out
