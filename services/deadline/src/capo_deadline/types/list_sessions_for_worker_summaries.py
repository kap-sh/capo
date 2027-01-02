"""Generated from Smithy shape ``com.amazonaws.deadline#ListSessionsForWorkerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.worker_session_summary

ListSessionsForWorkerSummaries: TypeAlias = list[
    "capo_deadline.types.worker_session_summary.WorkerSessionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListSessionsForWorkerSummaries:
    import capo_deadline.types.worker_session_summary

    out: ListSessionsForWorkerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.worker_session_summary._deserialize_json(item))
    return out
