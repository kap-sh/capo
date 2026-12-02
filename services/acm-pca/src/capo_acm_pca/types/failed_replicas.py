"""Generated from Smithy shape ``com.amazonaws.acmpca#FailedReplicas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.failed_replica

FailedReplicas: TypeAlias = list["capo_acm_pca.types.failed_replica.FailedReplica"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FailedReplicas) -> list:
    import capo_acm_pca.types.failed_replica

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.failed_replica.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> FailedReplicas:
    import capo_acm_pca.types.failed_replica

    out: FailedReplicas = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.failed_replica.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FailedReplicas) -> list:
    import capo_acm_pca.types.failed_replica

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.failed_replica.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> FailedReplicas:
    import capo_acm_pca.types.failed_replica

    out: FailedReplicas = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.failed_replica.deserialize_cbor(item))
    return out
