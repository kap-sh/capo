"""Generated from Smithy shape ``com.amazonaws.rum#CustomEvents``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.custom_events_status


class CustomEvents(TypedDict, closed=True):
    status: NotRequired["capo_rum.types.custom_events_status.CustomEventsStatus"]
    """<p>Specifies whether this app monitor allows the web client to define and send custom events. The default is for custom events to be <code>DISABLED</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomEvents) -> dict:
    out: dict = {}
    if "status" in value:
        out["Status"] = value["status"]
    return out


def _deserialize_json(data: dict) -> CustomEvents:
    out: CustomEvents = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
