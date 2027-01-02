"""Generated from Smithy shape ``com.amazonaws.rum#CreateAppMonitorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.app_monitor_id


class CreateAppMonitorResponse(TypedDict, closed=True):
    id: NotRequired["capo_rum.types.app_monitor_id.AppMonitorId"]
    """<p>The unique ID of the new app monitor.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAppMonitorResponse:
    out: CreateAppMonitorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
