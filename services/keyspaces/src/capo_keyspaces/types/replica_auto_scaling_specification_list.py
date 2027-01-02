"""Generated from Smithy shape ``com.amazonaws.keyspaces#ReplicaAutoScalingSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspaces.types.replica_auto_scaling_specification

ReplicaAutoScalingSpecificationList: TypeAlias = list[
    "capo_keyspaces.types.replica_auto_scaling_specification.ReplicaAutoScalingSpecification"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ReplicaAutoScalingSpecificationList:
    import capo_keyspaces.types.replica_auto_scaling_specification

    out: ReplicaAutoScalingSpecificationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_keyspaces.types.replica_auto_scaling_specification._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ReplicaAutoScalingSpecificationList:
    import capo_keyspaces.types.replica_auto_scaling_specification

    out: ReplicaAutoScalingSpecificationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_keyspaces.types.replica_auto_scaling_specification._deserialize_cbor(
                item
            )
        )
    return out
