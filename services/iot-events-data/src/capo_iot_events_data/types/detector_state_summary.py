"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#DetectorStateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.state_name


class DetectorStateSummary(TypedDict, closed=True):
    state_name: NotRequired["capo_iot_events_data.types.state_name.StateName"]
    """<p>The name of the state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectorStateSummary:
    out: DetectorStateSummary = {}  # type: ignore[typeddict-item]
    if data.get("stateName") is not None:
        out["state_name"] = data["stateName"]
    return out
