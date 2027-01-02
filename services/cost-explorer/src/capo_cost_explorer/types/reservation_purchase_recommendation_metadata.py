"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationPurchaseRecommendationMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class ReservationPurchaseRecommendationMetadata(TypedDict, closed=True):
    recommendation_id: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The ID for the recommendation.</p>"""
    generation_timestamp: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The timestamp for when Amazon Web Services made the recommendation.</p>"""
    additional_metadata: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>Additional metadata that might be applicable to the recommendation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservationPurchaseRecommendationMetadata:
    out: ReservationPurchaseRecommendationMetadata = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    if data.get("GenerationTimestamp") is not None:
        out["generation_timestamp"] = data["GenerationTimestamp"]
    if data.get("AdditionalMetadata") is not None:
        out["additional_metadata"] = data["AdditionalMetadata"]
    return out
