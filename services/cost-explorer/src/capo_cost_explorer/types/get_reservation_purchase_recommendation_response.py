"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetReservationPurchaseRecommendationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.reservation_purchase_recommendation_metadata
    import capo_cost_explorer.types.reservation_purchase_recommendations


class GetReservationPurchaseRecommendationResponse(TypedDict, closed=True):
    metadata: NotRequired[
        "capo_cost_explorer.types.reservation_purchase_recommendation_metadata.ReservationPurchaseRecommendationMetadata"
    ]
    """<p>Information about this specific recommendation call, such as the time stamp for when Cost Explorer generated this recommendation.</p>"""
    recommendations: NotRequired[
        "capo_cost_explorer.types.reservation_purchase_recommendations.ReservationPurchaseRecommendations"
    ]
    """<p>Recommendations for reservations to purchase.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The pagination token for the next set of retrievable results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetReservationPurchaseRecommendationResponse:
    out: GetReservationPurchaseRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_cost_explorer.types.reservation_purchase_recommendation_metadata

        out["metadata"] = (
            capo_cost_explorer.types.reservation_purchase_recommendation_metadata._deserialize_aws_json_1_1(
                data["Metadata"]
            )
        )
    if data.get("Recommendations") is not None:
        import capo_cost_explorer.types.reservation_purchase_recommendations

        out["recommendations"] = (
            capo_cost_explorer.types.reservation_purchase_recommendations._deserialize_aws_json_1_1(
                data["Recommendations"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
