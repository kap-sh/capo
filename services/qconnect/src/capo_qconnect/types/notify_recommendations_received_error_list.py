"""Generated from Smithy shape ``com.amazonaws.qconnect#NotifyRecommendationsReceivedErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.notify_recommendations_received_error

NotifyRecommendationsReceivedErrorList: TypeAlias = list[
    "capo_qconnect.types.notify_recommendations_received_error.NotifyRecommendationsReceivedError"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> NotifyRecommendationsReceivedErrorList:
    import capo_qconnect.types.notify_recommendations_received_error

    out: NotifyRecommendationsReceivedErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.notify_recommendations_received_error.deserialize_json(
                item
            )
        )
    return out
