"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetSavingsPlanPurchaseRecommendationDetailsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.recommendation_detail_id


class GetSavingsPlanPurchaseRecommendationDetailsRequest(TypedDict, closed=True):
    recommendation_detail_id: (
        "capo_cost_explorer.types.recommendation_detail_id.RecommendationDetailId"
    )
    """<p>The ID that is associated with the Savings Plan recommendation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: GetSavingsPlanPurchaseRecommendationDetailsRequest,
) -> dict:
    out: dict = {}
    out["RecommendationDetailId"] = value["recommendation_detail_id"]
    return out
