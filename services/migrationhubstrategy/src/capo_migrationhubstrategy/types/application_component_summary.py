"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ApplicationComponentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.app_type
    import capo_migrationhubstrategy.types.integer


class ApplicationComponentSummary(TypedDict, closed=True):
    app_type: NotRequired["capo_migrationhubstrategy.types.app_type.AppType"]
    """<p> Contains the name of application types. </p>"""
    count: NotRequired["capo_migrationhubstrategy.types.integer.Integer"]
    """<p> Contains the count of application type. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationComponentSummary:
    out: ApplicationComponentSummary = {}  # type: ignore[typeddict-item]
    if data.get("appType") is not None:
        out["app_type"] = data["appType"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    return out
