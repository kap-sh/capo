"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfClusterOperationV2Summary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.cluster_operation_v2_summary

__listOfClusterOperationV2Summary: TypeAlias = list[
    "capo_kafka.types.cluster_operation_v2_summary.ClusterOperationV2Summary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfClusterOperationV2Summary:
    import capo_kafka.types.cluster_operation_v2_summary

    out: __listOfClusterOperationV2Summary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kafka.types.cluster_operation_v2_summary._deserialize_json(item)
        )
    return out
