"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ReviewTemplatePillarReviewSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.review_template_pillar_review_summary

ReviewTemplatePillarReviewSummaries: TypeAlias = list[
    "capo_wellarchitected.types.review_template_pillar_review_summary.ReviewTemplatePillarReviewSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ReviewTemplatePillarReviewSummaries:
    import capo_wellarchitected.types.review_template_pillar_review_summary

    out: ReviewTemplatePillarReviewSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.review_template_pillar_review_summary.deserialize_json(
                item
            )
        )
    return out
