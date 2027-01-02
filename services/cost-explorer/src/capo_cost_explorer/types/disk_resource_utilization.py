"""Generated from Smithy shape ``com.amazonaws.costexplorer#DiskResourceUtilization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class DiskResourceUtilization(TypedDict, closed=True):
    disk_read_ops_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum number of read operations per second. </p>"""
    disk_write_ops_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum number of write operations per second. </p>"""
    disk_read_bytes_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum read throughput operations per second. </p>"""
    disk_write_bytes_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum write throughput operations per second. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DiskResourceUtilization:
    out: DiskResourceUtilization = {}  # type: ignore[typeddict-item]
    if data.get("DiskReadOpsPerSecond") is not None:
        out["disk_read_ops_per_second"] = data["DiskReadOpsPerSecond"]
    if data.get("DiskWriteOpsPerSecond") is not None:
        out["disk_write_ops_per_second"] = data["DiskWriteOpsPerSecond"]
    if data.get("DiskReadBytesPerSecond") is not None:
        out["disk_read_bytes_per_second"] = data["DiskReadBytesPerSecond"]
    if data.get("DiskWriteBytesPerSecond") is not None:
        out["disk_write_bytes_per_second"] = data["DiskWriteBytesPerSecond"]
    return out
