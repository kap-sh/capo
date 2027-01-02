"""Generated from Smithy shape ``com.amazonaws.rum#AppMonitorDetails``."""

from typing_extensions import NotRequired, TypedDict


class AppMonitorDetails(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the app monitor.</p>"""
    id: NotRequired["str"]
    """<p>The unique ID of the app monitor.</p>"""
    version: NotRequired["str"]
    """<p>The version of the app monitor.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AppMonitorDetails) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "id" in value:
        out["id"] = value["id"]
    if "version" in value:
        out["version"] = value["version"]
    return out
