"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfReplicationInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.replication_info

__listOfReplicationInfo: TypeAlias = list[
    "capo_kafka.types.replication_info.ReplicationInfo"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfReplicationInfo) -> list:
    import capo_kafka.types.replication_info

    out: list = []
    for item in value:
        out.append(capo_kafka.types.replication_info._serialize_json(item))
    return out
