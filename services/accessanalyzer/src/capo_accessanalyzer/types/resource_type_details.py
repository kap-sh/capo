"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ResourceTypeDetails``."""

from typing_extensions import NotRequired, TypedDict


class ResourceTypeDetails(TypedDict, closed=True):
    total_active_public: NotRequired["int"]
    """<p>The total number of active public findings for the resource type.</p>"""
    total_active_cross_account: NotRequired["int"]
    """<p>The total number of active cross-account findings for the resource type.</p>"""
    total_active_errors: NotRequired["int"]
    """<p>The total number of active errors for the resource type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceTypeDetails:
    out: ResourceTypeDetails = {}  # type: ignore[typeddict-item]
    if data.get("totalActivePublic") is not None:
        out["total_active_public"] = data["totalActivePublic"]
    if data.get("totalActiveCrossAccount") is not None:
        out["total_active_cross_account"] = data["totalActiveCrossAccount"]
    if data.get("totalActiveErrors") is not None:
        out["total_active_errors"] = data["totalActiveErrors"]
    return out
