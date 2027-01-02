"""Generated from Smithy shape ``com.amazonaws.qconnect#NotifyRecommendationsReceivedError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.notify_recommendations_received_error_message
    import capo_qconnect.types.recommendation_id


class NotifyRecommendationsReceivedError(TypedDict, closed=True):
    recommendation_id: NotRequired[
        "capo_qconnect.types.recommendation_id.RecommendationId"
    ]
    """<p>The identifier of the recommendation that is in error.</p>"""
    message: NotRequired[
        "capo_qconnect.types.notify_recommendations_received_error_message.NotifyRecommendationsReceivedErrorMessage"
    ]
    """<p>A recommendation is causing an error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotifyRecommendationsReceivedError:
    out: NotifyRecommendationsReceivedError = {}  # type: ignore[typeddict-item]
    if data.get("recommendationId") is not None:
        out["recommendation_id"] = data["recommendationId"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
