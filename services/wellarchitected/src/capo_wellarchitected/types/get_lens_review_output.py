"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetLensReviewOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_review
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.workload_id


class GetLensReviewOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]
    lens_review: NotRequired["capo_wellarchitected.types.lens_review.LensReview"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLensReviewOutput:
    out: GetLensReviewOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    if data.get("LensReview") is not None:
        import capo_wellarchitected.types.lens_review

        out["lens_review"] = capo_wellarchitected.types.lens_review._deserialize_json(
            data["LensReview"]
        )
    return out
