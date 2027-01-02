"""Generated from Smithy shape ``com.amazonaws.glue#BatchUpdatePartitionRequestEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.batch_update_partition_request_entry

BatchUpdatePartitionRequestEntryList: TypeAlias = list[
    "capo_glue.types.batch_update_partition_request_entry.BatchUpdatePartitionRequestEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchUpdatePartitionRequestEntryList) -> list:
    import capo_glue.types.batch_update_partition_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.batch_update_partition_request_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out
