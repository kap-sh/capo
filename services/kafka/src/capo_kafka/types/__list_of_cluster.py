"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfCluster``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.cluster

__listOfCluster: TypeAlias = list["capo_kafka.types.cluster.Cluster"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfCluster:
    import capo_kafka.types.cluster

    out: __listOfCluster = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.cluster._deserialize_json(item))
    return out
