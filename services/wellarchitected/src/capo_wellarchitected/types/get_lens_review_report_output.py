"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetLensReviewReportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_review_report
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.workload_id


class GetLensReviewReportOutput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]
    lens_review_report: NotRequired[
        "capo_wellarchitected.types.lens_review_report.LensReviewReport"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLensReviewReportOutput:
    out: GetLensReviewReportOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    if data.get("LensReviewReport") is not None:
        import capo_wellarchitected.types.lens_review_report

        out["lens_review_report"] = (
            capo_wellarchitected.types.lens_review_report._deserialize_json(
                data["LensReviewReport"]
            )
        )
    return out
