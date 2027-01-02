"""Generated from Smithy shape ``com.amazonaws.deadline#WorkerSearchSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.worker_search_summary

WorkerSearchSummaries: TypeAlias = list[
    "capo_deadline.types.worker_search_summary.WorkerSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkerSearchSummaries:
    import capo_deadline.types.worker_search_summary

    out: WorkerSearchSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.worker_search_summary._deserialize_json(item))
    return out
