"""Generated from Smithy shape ``com.amazonaws.connect#QueueSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.queue

QueueSearchSummaryList: TypeAlias = list["capo_connect.types.queue.Queue"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> QueueSearchSummaryList:
    import capo_connect.types.queue

    out: QueueSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.queue.deserialize_json(item))
    return out
