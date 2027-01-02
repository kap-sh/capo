"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#AcknowledgeActionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.note


class AcknowledgeActionConfiguration(TypedDict, closed=True):
    note: NotRequired["capo_iot_events_data.types.note.Note"]
    """<p>The note that you can leave when you acknowledge the alarm.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AcknowledgeActionConfiguration:
    out: AcknowledgeActionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("note") is not None:
        out["note"] = data["note"]
    return out
