"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_summary

ProtectedJobSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.protected_job_summary.ProtectedJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProtectedJobSummaryList:
    import capo_cleanrooms.types.protected_job_summary

    out: ProtectedJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.protected_job_summary._deserialize_json(item))
    return out
