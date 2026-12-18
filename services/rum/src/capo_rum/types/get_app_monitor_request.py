"""Generated from Smithy shape ``com.amazonaws.rum#GetAppMonitorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rum.types.app_monitor_name


class GetAppMonitorRequest(TypedDict, closed=True):
    name: "capo_rum.types.app_monitor_name.AppMonitorName"
    """<p>The app monitor to retrieve information for.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppMonitorRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAppMonitorRequest:
    out: GetAppMonitorRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
