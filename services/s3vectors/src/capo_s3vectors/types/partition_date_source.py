"""Generated from Smithy shape ``com.amazonaws.s3vectors#PartitionDateSource``."""

from typing import Literal, TypeAlias, cast

PartitionDateSource: TypeAlias = Literal[
    "EventTime",
    "DeliveryTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PartitionDateSource) -> str:
    return value


def _deserialize_json(data: str) -> PartitionDateSource:
    return cast(PartitionDateSource, data)
