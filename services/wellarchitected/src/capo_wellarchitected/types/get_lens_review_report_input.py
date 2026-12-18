"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetLensReviewReportInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.workload_id


class GetLensReviewReportInput(TypedDict, closed=True):
    workload_id: "capo_wellarchitected.types.workload_id.WorkloadId"
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: GetLensReviewReportInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetLensReviewReportInput:
    out: GetLensReviewReportInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    else:
        out["workload_id"] = ""
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    return out
