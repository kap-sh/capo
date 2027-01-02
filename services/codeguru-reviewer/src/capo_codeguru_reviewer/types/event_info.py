"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#EventInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.event_name
    import capo_codeguru_reviewer.types.event_state


class EventInfo(TypedDict, closed=True):
    name: NotRequired["capo_codeguru_reviewer.types.event_name.EventName"]
    """<p>The name of the event. The possible names are <code>pull_request</code>, <code>workflow_dispatch</code>, <code>schedule</code>, and <code>push</code> </p>"""
    state: NotRequired["capo_codeguru_reviewer.types.event_state.EventState"]
    """<p>The state of an event. The state might be open, closed, or another state.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EventInfo) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "state" in value:
        out["State"] = value["state"]
    return out


def _deserialize_json(data: dict) -> EventInfo:
    out: EventInfo = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    return out
