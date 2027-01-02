"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfReplicationInfoSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.replication_info_summary

__listOfReplicationInfoSummary: TypeAlias = list[
    "capo_kafka.types.replication_info_summary.ReplicationInfoSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfReplicationInfoSummary:
    import capo_kafka.types.replication_info_summary

    out: __listOfReplicationInfoSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.replication_info_summary._deserialize_json(item))
    return out
