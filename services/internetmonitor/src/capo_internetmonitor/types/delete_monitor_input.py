"""Generated from Smithy shape ``com.amazonaws.internetmonitor#DeleteMonitorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_internetmonitor.types.resource_name


class DeleteMonitorInput(TypedDict, closed=True):
    monitor_name: "capo_internetmonitor.types.resource_name.ResourceName"
    """<p>The name of the monitor to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMonitorInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMonitorInput:
    out: DeleteMonitorInput = {}  # type: ignore[typeddict-item]
    if data.get("MonitorName") is not None:
        out["monitor_name"] = data["MonitorName"]
    else:
        out["monitor_name"] = ""
    return out
