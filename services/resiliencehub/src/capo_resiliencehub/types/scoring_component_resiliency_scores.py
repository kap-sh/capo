"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ScoringComponentResiliencyScores``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.resiliency_score_type
    import capo_resiliencehub.types.scoring_component_resiliency_score

ScoringComponentResiliencyScores: TypeAlias = dict[
    "capo_resiliencehub.types.resiliency_score_type.ResiliencyScoreType",
    "capo_resiliencehub.types.scoring_component_resiliency_score.ScoringComponentResiliencyScore",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScoringComponentResiliencyScores:
    out: ScoringComponentResiliencyScores = {}
    for key, value in data.items():
        import capo_resiliencehub.types.resiliency_score_type

        if value is None:
            continue
        import capo_resiliencehub.types.scoring_component_resiliency_score

        out[capo_resiliencehub.types.resiliency_score_type._deserialize_json(key)] = (
            capo_resiliencehub.types.scoring_component_resiliency_score._deserialize_json(
                value
            )
        )
    return out
