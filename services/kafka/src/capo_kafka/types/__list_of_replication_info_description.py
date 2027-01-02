"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfReplicationInfoDescription``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.replication_info_description

__listOfReplicationInfoDescription: TypeAlias = list[
    "capo_kafka.types.replication_info_description.ReplicationInfoDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfReplicationInfoDescription:
    import capo_kafka.types.replication_info_description

    out: __listOfReplicationInfoDescription = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kafka.types.replication_info_description._deserialize_json(item)
        )
    return out
