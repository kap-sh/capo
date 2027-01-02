"""Generated from Smithy shape ``com.amazonaws.rum#DeleteAppMonitorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rum.types.app_monitor_name


class DeleteAppMonitorRequest(TypedDict, closed=True):
    name: "capo_rum.types.app_monitor_name.AppMonitorName"
    """<p>The name of the app monitor to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAppMonitorRequest) -> dict:
    out: dict = {}
    return out
