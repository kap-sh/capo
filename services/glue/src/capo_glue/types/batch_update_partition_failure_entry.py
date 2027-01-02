"""Generated from Smithy shape ``com.amazonaws.glue#BatchUpdatePartitionFailureEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.bounded_partition_value_list
    import capo_glue.types.error_detail


class BatchUpdatePartitionFailureEntry(TypedDict, closed=True):
    partition_value_list: NotRequired[
        "capo_glue.types.bounded_partition_value_list.BoundedPartitionValueList"
    ]
    """<p>A list of values defining the partitions.</p>"""
    error_detail: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>The details about the batch update partition error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchUpdatePartitionFailureEntry:
    out: BatchUpdatePartitionFailureEntry = {}  # type: ignore[typeddict-item]
    if data.get("PartitionValueList") is not None:
        import capo_glue.types.bounded_partition_value_list

        out["partition_value_list"] = (
            capo_glue.types.bounded_partition_value_list._deserialize_aws_json_1_1(
                data["PartitionValueList"]
            )
        )
    if data.get("ErrorDetail") is not None:
        import capo_glue.types.error_detail

        out["error_detail"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["ErrorDetail"]
        )
    return out
