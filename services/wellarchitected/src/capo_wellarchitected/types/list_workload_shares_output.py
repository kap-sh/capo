"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListWorkloadSharesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_share_summaries


class ListWorkloadSharesOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    workload_share_summaries: NotRequired[
        "capo_wellarchitected.types.workload_share_summaries.WorkloadShareSummaries"
    ]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkloadSharesOutput:
    out: ListWorkloadSharesOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadShareSummaries") is not None:
        import capo_wellarchitected.types.workload_share_summaries

        out["workload_share_summaries"] = (
            capo_wellarchitected.types.workload_share_summaries._deserialize_json(
                data["WorkloadShareSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
