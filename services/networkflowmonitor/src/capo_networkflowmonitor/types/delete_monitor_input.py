"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#DeleteMonitorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.resource_name


class DeleteMonitorInput(TypedDict, closed=True):
    monitor_name: "capo_networkflowmonitor.types.resource_name.ResourceName"
    """<p>The name of the monitor to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteMonitorInput) -> dict:
    out: dict = {}
    return out
