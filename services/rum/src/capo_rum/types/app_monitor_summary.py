"""Generated from Smithy shape ``com.amazonaws.rum#AppMonitorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.app_monitor_id
    import capo_rum.types.app_monitor_name
    import capo_rum.types.app_monitor_platform
    import capo_rum.types.iso_timestamp_string
    import capo_rum.types.state_enum


class AppMonitorSummary(TypedDict, closed=True):
    name: NotRequired["capo_rum.types.app_monitor_name.AppMonitorName"]
    """<p>The name of this app monitor.</p>"""
    id: NotRequired["capo_rum.types.app_monitor_id.AppMonitorId"]
    """<p>The unique ID of this app monitor.</p>"""
    created: NotRequired["capo_rum.types.iso_timestamp_string.ISOTimestampString"]
    """<p>The date and time that the app monitor was created.</p>"""
    last_modified: NotRequired["capo_rum.types.iso_timestamp_string.ISOTimestampString"]
    """<p>The date and time of the most recent changes to this app monitor's configuration.</p>"""
    state: NotRequired["capo_rum.types.state_enum.StateEnum"]
    """<p>The current state of this app monitor.</p>"""
    platform: NotRequired["capo_rum.types.app_monitor_platform.AppMonitorPlatform"]
    """<p>The platform type for this app monitor. Valid values are <code>Web</code> for web applications, <code>Android</code> for Android applications, and <code>iOS</code> for IOS applications.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppMonitorSummary:
    out: AppMonitorSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Created") is not None:
        out["created"] = data["Created"]
    if data.get("LastModified") is not None:
        out["last_modified"] = data["LastModified"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("Platform") is not None:
        out["platform"] = data["Platform"]
    return out
