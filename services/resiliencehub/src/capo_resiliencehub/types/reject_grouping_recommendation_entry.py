"""Generated from Smithy shape ``com.amazonaws.resiliencehub#RejectGroupingRecommendationEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.grouping_recommendation_rejection_reason
    import capo_resiliencehub.types.string255


class RejectGroupingRecommendationEntry(TypedDict, closed=True):
    grouping_recommendation_id: "capo_resiliencehub.types.string255.String255"
    """<p>Indicates the identifier of the grouping recommendation.</p>"""
    rejection_reason: NotRequired[
        "capo_resiliencehub.types.grouping_recommendation_rejection_reason.GroupingRecommendationRejectionReason"
    ]
    """<p>Indicates the reason you had selected while rejecting a grouping recommendation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RejectGroupingRecommendationEntry) -> dict:
    out: dict = {}
    out["groupingRecommendationId"] = value["grouping_recommendation_id"]
    if "rejection_reason" in value:
        import capo_resiliencehub.types.grouping_recommendation_rejection_reason

        out["rejectionReason"] = (
            capo_resiliencehub.types.grouping_recommendation_rejection_reason._serialize_json(
                value["rejection_reason"]
            )
        )
    return out
