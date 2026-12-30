"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadShareSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_share_summary

WorkloadShareSummaries: TypeAlias = list[
    "capo_wellarchitected.types.workload_share_summary.WorkloadShareSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> WorkloadShareSummaries:
    import capo_wellarchitected.types.workload_share_summary

    out: WorkloadShareSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.workload_share_summary.deserialize_json(item)
        )
    return out
