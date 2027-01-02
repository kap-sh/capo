"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfReplicatorSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.replicator_summary

__listOfReplicatorSummary: TypeAlias = list[
    "capo_kafka.types.replicator_summary.ReplicatorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfReplicatorSummary:
    import capo_kafka.types.replicator_summary

    out: __listOfReplicatorSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.replicator_summary._deserialize_json(item))
    return out
