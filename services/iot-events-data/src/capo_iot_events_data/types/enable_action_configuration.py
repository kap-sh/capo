"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#EnableActionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.note


class EnableActionConfiguration(TypedDict, closed=True):
    note: NotRequired["capo_iot_events_data.types.note.Note"]
    """<p>The note that you can leave when you enable the alarm.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnableActionConfiguration:
    out: EnableActionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("note") is not None:
        out["note"] = data["note"]
    return out
