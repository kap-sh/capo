"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListWorkloadsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.workload_summaries


class ListWorkloadsOutput(TypedDict, closed=True):
    workload_summaries: NotRequired[
        "capo_wellarchitected.types.workload_summaries.WorkloadSummaries"
    ]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkloadsOutput:
    out: ListWorkloadsOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadSummaries") is not None:
        import capo_wellarchitected.types.workload_summaries

        out["workload_summaries"] = (
            capo_wellarchitected.types.workload_summaries._deserialize_json(
                data["WorkloadSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
