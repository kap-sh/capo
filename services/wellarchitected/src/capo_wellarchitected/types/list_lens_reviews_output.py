"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListLensReviewsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_review_summaries
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.workload_id


class ListLensReviewsOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]
    lens_review_summaries: NotRequired[
        "capo_wellarchitected.types.lens_review_summaries.LensReviewSummaries"
    ]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLensReviewsOutput:
    out: ListLensReviewsOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    if data.get("LensReviewSummaries") is not None:
        import capo_wellarchitected.types.lens_review_summaries

        out["lens_review_summaries"] = (
            capo_wellarchitected.types.lens_review_summaries._deserialize_json(
                data["LensReviewSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
