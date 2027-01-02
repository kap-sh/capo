"""Generated from Smithy shape ``com.amazonaws.deadline#QueueSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.queue_summary

QueueSummaries: TypeAlias = list["capo_deadline.types.queue_summary.QueueSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueueSummaries:
    import capo_deadline.types.queue_summary

    out: QueueSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.queue_summary._deserialize_json(item))
    return out
