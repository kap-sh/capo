"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PillarReviewSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.pillar_review_summary

PillarReviewSummaries: TypeAlias = list[
    "capo_wellarchitected.types.pillar_review_summary.PillarReviewSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PillarReviewSummaries:
    import capo_wellarchitected.types.pillar_review_summary

    out: PillarReviewSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.pillar_review_summary._deserialize_json(item)
        )
    return out
