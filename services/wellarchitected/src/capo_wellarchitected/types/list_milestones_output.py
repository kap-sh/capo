"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListMilestonesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.milestone_summaries
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.workload_id


class ListMilestonesOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    milestone_summaries: NotRequired[
        "capo_wellarchitected.types.milestone_summaries.MilestoneSummaries"
    ]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMilestonesOutput:
    out: ListMilestonesOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("MilestoneSummaries") is not None:
        import capo_wellarchitected.types.milestone_summaries

        out["milestone_summaries"] = (
            capo_wellarchitected.types.milestone_summaries._deserialize_json(
                data["MilestoneSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
