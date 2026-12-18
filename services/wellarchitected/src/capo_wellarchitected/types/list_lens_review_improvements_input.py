"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListLensReviewImprovementsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.question_priority
    import capo_wellarchitected.types.workload_id


class ListLensReviewImprovementsInput(TypedDict, closed=True):
    workload_id: "capo_wellarchitected.types.workload_id.WorkloadId"
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for this request.</p>"""
    question_priority: NotRequired[
        "capo_wellarchitected.types.question_priority.QuestionPriority"
    ]
    """<p>The priority of the question.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListLensReviewImprovementsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListLensReviewImprovementsInput:
    out: ListLensReviewImprovementsInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    else:
        out["workload_id"] = ""
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("QuestionPriority") is not None:
        import capo_wellarchitected.types.question_priority

        out["question_priority"] = (
            capo_wellarchitected.types.question_priority.deserialize_json(
                data["QuestionPriority"]
            )
        )
    return out
