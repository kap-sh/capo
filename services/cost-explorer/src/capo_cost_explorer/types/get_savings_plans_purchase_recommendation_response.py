"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetSavingsPlansPurchaseRecommendationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.savings_plans_purchase_recommendation
    import capo_cost_explorer.types.savings_plans_purchase_recommendation_metadata


class GetSavingsPlansPurchaseRecommendationResponse(TypedDict, closed=True):
    metadata: NotRequired[
        "capo_cost_explorer.types.savings_plans_purchase_recommendation_metadata.SavingsPlansPurchaseRecommendationMetadata"
    ]
    """<p>Information that regards this specific recommendation set.</p>"""
    savings_plans_purchase_recommendation: NotRequired[
        "capo_cost_explorer.types.savings_plans_purchase_recommendation.SavingsPlansPurchaseRecommendation"
    ]
    """<p>Contains your request parameters, Savings Plan Recommendations Summary, and Details.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetSavingsPlansPurchaseRecommendationResponse:
    out: GetSavingsPlansPurchaseRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_cost_explorer.types.savings_plans_purchase_recommendation_metadata

        out["metadata"] = (
            capo_cost_explorer.types.savings_plans_purchase_recommendation_metadata._deserialize_aws_json_1_1(
                data["Metadata"]
            )
        )
    if data.get("SavingsPlansPurchaseRecommendation") is not None:
        import capo_cost_explorer.types.savings_plans_purchase_recommendation

        out["savings_plans_purchase_recommendation"] = (
            capo_cost_explorer.types.savings_plans_purchase_recommendation._deserialize_aws_json_1_1(
                data["SavingsPlansPurchaseRecommendation"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
