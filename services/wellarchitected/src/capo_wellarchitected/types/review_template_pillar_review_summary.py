"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ReviewTemplatePillarReviewSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.pillar_name
    import capo_wellarchitected.types.question_counts


class ReviewTemplatePillarReviewSummary(TypedDict, closed=True):
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    pillar_name: NotRequired["capo_wellarchitected.types.pillar_name.PillarName"]
    notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    question_counts: NotRequired[
        "capo_wellarchitected.types.question_counts.QuestionCounts"
    ]
    """<p>A count of how many questions are answered and unanswered in the requested pillar of the lens review.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReviewTemplatePillarReviewSummary:
    out: ReviewTemplatePillarReviewSummary = {}  # type: ignore[typeddict-item]
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("PillarName") is not None:
        out["pillar_name"] = data["PillarName"]
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("QuestionCounts") is not None:
        import capo_wellarchitected.types.question_counts

        out["question_counts"] = (
            capo_wellarchitected.types.question_counts._deserialize_json(
                data["QuestionCounts"]
            )
        )
    return out
