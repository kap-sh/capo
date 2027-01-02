"""Generated from Smithy shape ``com.amazonaws.dataexchange#CreateEventActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.action
    import capo_dataexchange.types.event
    import capo_dataexchange.types.map_of__string


class CreateEventActionRequest(TypedDict, closed=True):
    action: "capo_dataexchange.types.action.Action"
    """<p>What occurs after a certain event.</p>"""
    event: "capo_dataexchange.types.event.Event"
    """<p>What occurs to start an action.</p>"""
    tags: NotRequired["capo_dataexchange.types.map_of__string.MapOf__string"]
    """<p>Key-value pairs that you can associate with the event action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEventActionRequest) -> dict:
    out: dict = {}
    import capo_dataexchange.types.action

    out["Action"] = capo_dataexchange.types.action._serialize_json(value["action"])
    import capo_dataexchange.types.event

    out["Event"] = capo_dataexchange.types.event._serialize_json(value["event"])
    if "tags" in value:
        import capo_dataexchange.types.map_of__string

        out["Tags"] = capo_dataexchange.types.map_of__string._serialize_json(
            value["tags"]
        )
    return out
