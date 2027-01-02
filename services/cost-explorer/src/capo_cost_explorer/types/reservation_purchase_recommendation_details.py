"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationPurchaseRecommendationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.reservation_purchase_recommendation_detail

ReservationPurchaseRecommendationDetails: TypeAlias = list[
    "capo_cost_explorer.types.reservation_purchase_recommendation_detail.ReservationPurchaseRecommendationDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservationPurchaseRecommendationDetails:
    import capo_cost_explorer.types.reservation_purchase_recommendation_detail

    out: ReservationPurchaseRecommendationDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.reservation_purchase_recommendation_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
