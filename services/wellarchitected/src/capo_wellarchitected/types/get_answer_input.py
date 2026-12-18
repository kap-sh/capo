"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetAnswerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.question_id
    import capo_wellarchitected.types.workload_id


class GetAnswerInput(TypedDict, closed=True):
    workload_id: "capo_wellarchitected.types.workload_id.WorkloadId"
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    question_id: "capo_wellarchitected.types.question_id.QuestionId"
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: GetAnswerInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAnswerInput:
    out: GetAnswerInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    else:
        out["workload_id"] = ""
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    else:
        out["question_id"] = ""
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    return out
