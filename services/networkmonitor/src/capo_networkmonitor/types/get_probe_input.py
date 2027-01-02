"""Generated from Smithy shape ``com.amazonaws.networkmonitor#GetProbeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmonitor.types.probe_id
    import capo_networkmonitor.types.resource_name


class GetProbeInput(TypedDict, closed=True):
    monitor_name: "capo_networkmonitor.types.resource_name.ResourceName"
    """<p>The name of the monitor associated with the probe. Run <code>ListMonitors</code> to get a list of monitor names.</p>"""
    probe_id: "capo_networkmonitor.types.probe_id.ProbeId"
    """<p>The ID of the probe to get information about. Run <code>GetMonitor</code> action to get a list of probes and probe IDs for the monitor.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProbeInput) -> dict:
    out: dict = {}
    return out
