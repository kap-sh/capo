"""Generated from Smithy shape ``com.amazonaws.costexplorer#EBSResourceUtilization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class EBSResourceUtilization(TypedDict, closed=True):
    ebs_read_ops_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum number of read operations per second. </p>"""
    ebs_write_ops_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum number of write operations per second. </p>"""
    ebs_read_bytes_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum size of read operations per second </p>"""
    ebs_write_bytes_per_second: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum size of write operations per second. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EBSResourceUtilization:
    out: EBSResourceUtilization = {}  # type: ignore[typeddict-item]
    if data.get("EbsReadOpsPerSecond") is not None:
        out["ebs_read_ops_per_second"] = data["EbsReadOpsPerSecond"]
    if data.get("EbsWriteOpsPerSecond") is not None:
        out["ebs_write_ops_per_second"] = data["EbsWriteOpsPerSecond"]
    if data.get("EbsReadBytesPerSecond") is not None:
        out["ebs_read_bytes_per_second"] = data["EbsReadBytesPerSecond"]
    if data.get("EbsWriteBytesPerSecond") is not None:
        out["ebs_write_bytes_per_second"] = data["EbsWriteBytesPerSecond"]
    return out
