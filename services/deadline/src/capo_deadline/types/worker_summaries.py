"""Generated from Smithy shape ``com.amazonaws.deadline#WorkerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.worker_summary

WorkerSummaries: TypeAlias = list["capo_deadline.types.worker_summary.WorkerSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkerSummaries:
    import capo_deadline.types.worker_summary

    out: WorkerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.worker_summary._deserialize_json(item))
    return out
