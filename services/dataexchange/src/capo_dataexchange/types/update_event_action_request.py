"""Generated from Smithy shape ``com.amazonaws.dataexchange#UpdateEventActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.__string
    import capo_dataexchange.types.action


class UpdateEventActionRequest(TypedDict, closed=True):
    action: NotRequired["capo_dataexchange.types.action.Action"]
    """<p>What occurs after a certain event.</p>"""
    event_action_id: "capo_dataexchange.types.__string.__string"
    """<p>The unique identifier for the event action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateEventActionRequest) -> dict:
    out: dict = {}
    if "action" in value:
        import capo_dataexchange.types.action

        out["Action"] = capo_dataexchange.types.action._serialize_json(value["action"])
    return out
