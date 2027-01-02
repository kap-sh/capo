"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationPurchaseRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.reservation_purchase_recommendation

ReservationPurchaseRecommendations: TypeAlias = list[
    "capo_cost_explorer.types.reservation_purchase_recommendation.ReservationPurchaseRecommendation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservationPurchaseRecommendations:
    import capo_cost_explorer.types.reservation_purchase_recommendation

    out: ReservationPurchaseRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.reservation_purchase_recommendation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
