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
def _serialize_json(value: ListLensReviewImprovementsInput) -> dict:
    out: dict = {}
    return out
