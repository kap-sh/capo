"""Generated from Smithy shape ``com.amazonaws.connect#ChatMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.chat_contact_metrics
    import capo_connect.types.participant_metrics


class ChatMetrics(TypedDict, closed=True):
    chat_contact_metrics: NotRequired[
        "capo_connect.types.chat_contact_metrics.ChatContactMetrics"
    ]
    """<p>Information about the overall participant interactions at the contact level.</p>"""
    agent_metrics: NotRequired[
        "capo_connect.types.participant_metrics.ParticipantMetrics"
    ]
    """<p>Information about agent interactions in a contact.</p>"""
    customer_metrics: NotRequired[
        "capo_connect.types.participant_metrics.ParticipantMetrics"
    ]
    """<p>Information about customer interactions in a contact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChatMetrics:
    out: ChatMetrics = {}  # type: ignore[typeddict-item]
    if data.get("ChatContactMetrics") is not None:
        import capo_connect.types.chat_contact_metrics

        out["chat_contact_metrics"] = (
            capo_connect.types.chat_contact_metrics._deserialize_json(
                data["ChatContactMetrics"]
            )
        )
    if data.get("AgentMetrics") is not None:
        import capo_connect.types.participant_metrics

        out["agent_metrics"] = capo_connect.types.participant_metrics._deserialize_json(
            data["AgentMetrics"]
        )
    if data.get("CustomerMetrics") is not None:
        import capo_connect.types.participant_metrics

        out["customer_metrics"] = (
            capo_connect.types.participant_metrics._deserialize_json(
                data["CustomerMetrics"]
            )
        )
    return out
