"""Generated from Smithy shape ``com.amazonaws.personalizeevents#PutActionInteractionsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize_events.types.action_interactions_list
    import capo_personalize_events.types.string_type


class PutActionInteractionsRequest(TypedDict, closed=True):
    tracking_id: "capo_personalize_events.types.string_type.StringType"
    """<p>The ID of your action interaction event tracker. When you create an Action interactions dataset, Amazon Personalize creates an action interaction event tracker for you. For more information, see <a href="https://docs.aws.amazon.com/personalize/latest/dg/action-interaction-tracker-id.html">Action interaction event tracker ID</a>.</p>"""
    action_interactions: (
        "capo_personalize_events.types.action_interactions_list.ActionInteractionsList"
    )
    """<p>A list of action interaction events from the session.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutActionInteractionsRequest) -> dict:
    out: dict = {}
    out["trackingId"] = value["tracking_id"]
    import capo_personalize_events.types.action_interactions_list

    out["actionInteractions"] = (
        capo_personalize_events.types.action_interactions_list._serialize_json(
            value["action_interactions"]
        )
    )
    return out


def _redact_sensitive(value: PutActionInteractionsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "action_interactions" in value:
        import capo_personalize_events.types.action_interactions_list

        out["action_interactions"] = (
            capo_personalize_events.types.action_interactions_list._redact_sensitive(
                value["action_interactions"]
            )
        )
    return out
