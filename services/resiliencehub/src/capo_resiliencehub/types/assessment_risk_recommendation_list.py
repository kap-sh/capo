"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AssessmentRiskRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.assessment_risk_recommendation

AssessmentRiskRecommendationList: TypeAlias = list[
    "capo_resiliencehub.types.assessment_risk_recommendation.AssessmentRiskRecommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssessmentRiskRecommendationList:
    import capo_resiliencehub.types.assessment_risk_recommendation

    out: AssessmentRiskRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.assessment_risk_recommendation._deserialize_json(
                item
            )
        )
    return out
