"""Generated from Smithy shape ``com.amazonaws.cloudhsm#PartitionSerialList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm.types.partition_serial

PartitionSerialList: TypeAlias = list[
    "capo_cloudhsm.types.partition_serial.PartitionSerial"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartitionSerialList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> PartitionSerialList:
    return [item for item in data if item is not None]
