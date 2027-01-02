"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ServerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.integer
    import capo_migrationhubstrategy.types.server_os_type


class ServerSummary(TypedDict, closed=True):
    server_os_type: NotRequired[
        "capo_migrationhubstrategy.types.server_os_type.ServerOsType"
    ]
    """<p> Type of operating system for the servers. </p>"""
    count: NotRequired["capo_migrationhubstrategy.types.integer.Integer"]
    """<p> Number of servers. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServerSummary:
    out: ServerSummary = {}  # type: ignore[typeddict-item]
    if data.get("ServerOsType") is not None:
        out["server_os_type"] = data["ServerOsType"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    return out
