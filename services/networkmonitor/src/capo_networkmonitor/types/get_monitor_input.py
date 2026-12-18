"""Generated from Smithy shape ``com.amazonaws.networkmonitor#GetMonitorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmonitor.types.resource_name


class GetMonitorInput(TypedDict, closed=True):
    monitor_name: "capo_networkmonitor.types.resource_name.ResourceName"
    """<p>The name of the monitor that details are returned for.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetMonitorInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetMonitorInput:
    out: GetMonitorInput = {}  # type: ignore[typeddict-item]
    if data.get("monitorName") is not None:
        out["monitor_name"] = data["monitorName"]
    else:
        out["monitor_name"] = ""
    return out
