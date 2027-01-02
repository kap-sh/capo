"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#OSInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.os_type
    import capo_migrationhubstrategy.types.os_version


class OSInfo(TypedDict, closed=True):
    type: NotRequired["capo_migrationhubstrategy.types.os_type.OSType"]
    """<p> Information about the type of operating system. </p>"""
    version: NotRequired["capo_migrationhubstrategy.types.os_version.OSVersion"]
    """<p> Information about the version of operating system. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OSInfo:
    out: OSInfo = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
