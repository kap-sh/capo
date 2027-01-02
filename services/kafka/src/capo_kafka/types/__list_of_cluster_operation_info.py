"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfClusterOperationInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.cluster_operation_info

__listOfClusterOperationInfo: TypeAlias = list[
    "capo_kafka.types.cluster_operation_info.ClusterOperationInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfClusterOperationInfo:
    import capo_kafka.types.cluster_operation_info

    out: __listOfClusterOperationInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.cluster_operation_info._deserialize_json(item))
    return out
