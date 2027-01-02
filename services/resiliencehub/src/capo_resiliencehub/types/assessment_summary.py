"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AssessmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.assessment_risk_recommendation_list
    import capo_resiliencehub.types.string500


class AssessmentSummary(TypedDict, closed=True):
    summary: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>Indicates a concise summary that provides an overview of the Resilience Hub assessment.</p> <note> <p>This property is available only in the US East (N. Virginia) Region.</p> </note>"""
    risk_recommendations: NotRequired[
        "capo_resiliencehub.types.assessment_risk_recommendation_list.AssessmentRiskRecommendationList"
    ]
    """<p>Indicates the top risks and recommendations identified by the Resilience Hub assessment, each representing a specific risk and the corresponding recommendation to address it.</p> <note> <p>This property is available only in the US East (N. Virginia) Region.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentSummary:
    out: AssessmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    if data.get("riskRecommendations") is not None:
        import capo_resiliencehub.types.assessment_risk_recommendation_list

        out["risk_recommendations"] = (
            capo_resiliencehub.types.assessment_risk_recommendation_list._deserialize_json(
                data["riskRecommendations"]
            )
        )
    return out
