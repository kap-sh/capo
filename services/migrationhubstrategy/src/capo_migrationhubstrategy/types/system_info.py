"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#SystemInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.network_info_list
    import capo_migrationhubstrategy.types.os_info
    import capo_migrationhubstrategy.types.string


class SystemInfo(TypedDict, closed=True):
    os_info: NotRequired["capo_migrationhubstrategy.types.os_info.OSInfo"]
    """<p> Operating system corresponding to a server. </p>"""
    file_system_type: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> File system type for the server. </p>"""
    network_info_list: NotRequired[
        "capo_migrationhubstrategy.types.network_info_list.NetworkInfoList"
    ]
    """<p> Networking information related to a server. </p>"""
    cpu_architecture: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> CPU architecture type for the server. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SystemInfo:
    out: SystemInfo = {}  # type: ignore[typeddict-item]
    if data.get("osInfo") is not None:
        import capo_migrationhubstrategy.types.os_info

        out["os_info"] = capo_migrationhubstrategy.types.os_info._deserialize_json(
            data["osInfo"]
        )
    if data.get("fileSystemType") is not None:
        out["file_system_type"] = data["fileSystemType"]
    if data.get("networkInfoList") is not None:
        import capo_migrationhubstrategy.types.network_info_list

        out["network_info_list"] = (
            capo_migrationhubstrategy.types.network_info_list._deserialize_json(
                data["networkInfoList"]
            )
        )
    if data.get("cpuArchitecture") is not None:
        out["cpu_architecture"] = data["cpuArchitecture"]
    return out
