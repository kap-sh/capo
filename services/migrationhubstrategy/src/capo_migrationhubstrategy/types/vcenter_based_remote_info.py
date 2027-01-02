"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#VcenterBasedRemoteInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.os_type
    import capo_migrationhubstrategy.types.string


class VcenterBasedRemoteInfo(TypedDict, closed=True):
    vcenter_configuration_time_stamp: NotRequired[
        "capo_migrationhubstrategy.types.string.String"
    ]
    """<p>The time when the remote server based on vCenter was last configured.</p>"""
    os_type: NotRequired["capo_migrationhubstrategy.types.os_type.OSType"]
    """<p>The type of the operating system.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VcenterBasedRemoteInfo:
    out: VcenterBasedRemoteInfo = {}  # type: ignore[typeddict-item]
    if data.get("vcenterConfigurationTimeStamp") is not None:
        out["vcenter_configuration_time_stamp"] = data["vcenterConfigurationTimeStamp"]
    if data.get("osType") is not None:
        out["os_type"] = data["osType"]
    return out
