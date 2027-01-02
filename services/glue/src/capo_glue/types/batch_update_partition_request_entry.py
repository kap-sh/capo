"""Generated from Smithy shape ``com.amazonaws.glue#BatchUpdatePartitionRequestEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.bounded_partition_value_list
    import capo_glue.types.partition_input


class BatchUpdatePartitionRequestEntry(TypedDict, closed=True):
    partition_value_list: (
        "capo_glue.types.bounded_partition_value_list.BoundedPartitionValueList"
    )
    """<p>A list of values defining the partitions.</p>"""
    partition_input: "capo_glue.types.partition_input.PartitionInput"
    """<p>The structure used to update a partition.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchUpdatePartitionRequestEntry) -> dict:
    out: dict = {}
    import capo_glue.types.bounded_partition_value_list

    out["PartitionValueList"] = (
        capo_glue.types.bounded_partition_value_list._serialize_aws_json_1_1(
            value["partition_value_list"]
        )
    )
    import capo_glue.types.partition_input

    out["PartitionInput"] = capo_glue.types.partition_input._serialize_aws_json_1_1(
        value["partition_input"]
    )
    return out
