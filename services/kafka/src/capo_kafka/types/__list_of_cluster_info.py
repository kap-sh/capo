"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfClusterInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.cluster_info

__listOfClusterInfo: TypeAlias = list["capo_kafka.types.cluster_info.ClusterInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfClusterInfo:
    import capo_kafka.types.cluster_info

    out: __listOfClusterInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.cluster_info._deserialize_json(item))
    return out
