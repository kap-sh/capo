"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateLensReviewOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_review
    import capo_wellarchitected.types.workload_id


class UpdateLensReviewOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    lens_review: NotRequired["capo_wellarchitected.types.lens_review.LensReview"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateLensReviewOutput:
    out: UpdateLensReviewOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("LensReview") is not None:
        import capo_wellarchitected.types.lens_review

        out["lens_review"] = capo_wellarchitected.types.lens_review._deserialize_json(
            data["LensReview"]
        )
    return out
