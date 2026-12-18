"""Generated from Smithy shape ``com.amazonaws.networkmonitor#DeleteProbeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmonitor.types.probe_id
    import capo_networkmonitor.types.resource_name


class DeleteProbeInput(TypedDict, closed=True):
    monitor_name: "capo_networkmonitor.types.resource_name.ResourceName"
    """<p>The name of the monitor to delete. </p>"""
    probe_id: "capo_networkmonitor.types.probe_id.ProbeId"
    """<p>The ID of the probe to delete. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProbeInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProbeInput:
    out: DeleteProbeInput = {}  # type: ignore[typeddict-item]
    if data.get("monitorName") is not None:
        out["monitor_name"] = data["monitorName"]
    else:
        out["monitor_name"] = ""
    if data.get("probeId") is not None:
        out["probe_id"] = data["probeId"]
    else:
        out["probe_id"] = ""
    return out
