"""Generated from Smithy shape ``com.amazonaws.firehose#PartitionFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.partition_field

PartitionFields: TypeAlias = list["capo_firehose.types.partition_field.PartitionField"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartitionFields) -> list:
    import capo_firehose.types.partition_field

    out: list = []
    for item in value:
        out.append(capo_firehose.types.partition_field._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> PartitionFields:
    import capo_firehose.types.partition_field

    out: PartitionFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_firehose.types.partition_field._deserialize_aws_json_1_1(item))
    return out
