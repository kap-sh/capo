"""Generated from Smithy shape ``com.amazonaws.connect#QueueSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.queue_summary

QueueSummaryList: TypeAlias = list["capo_connect.types.queue_summary.QueueSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueueSummaryList:
    import capo_connect.types.queue_summary

    out: QueueSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.queue_summary._deserialize_json(item))
    return out
