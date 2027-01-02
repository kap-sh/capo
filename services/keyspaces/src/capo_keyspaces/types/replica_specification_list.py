"""Generated from Smithy shape ``com.amazonaws.keyspaces#ReplicaSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspaces.types.replica_specification

ReplicaSpecificationList: TypeAlias = list[
    "capo_keyspaces.types.replica_specification.ReplicaSpecification"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplicaSpecificationList) -> list:
    import capo_keyspaces.types.replica_specification

    out: list = []
    for item in value:
        out.append(
            capo_keyspaces.types.replica_specification._serialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReplicaSpecificationList) -> list:
    import capo_keyspaces.types.replica_specification

    out: list = []
    for item in value:
        out.append(capo_keyspaces.types.replica_specification._serialize_cbor(item))
    return out
