"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_summary

WorkloadSummaries: TypeAlias = list[
    "capo_wellarchitected.types.workload_summary.WorkloadSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WorkloadSummaries:
    import capo_wellarchitected.types.workload_summary

    out: WorkloadSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.workload_summary._deserialize_json(item))
    return out
