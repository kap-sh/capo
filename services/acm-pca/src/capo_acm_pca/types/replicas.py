"""Generated from Smithy shape ``com.amazonaws.acmpca#Replicas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.replica

Replicas: TypeAlias = list["capo_acm_pca.types.replica.Replica"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Replicas) -> list:
    import capo_acm_pca.types.replica

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.replica.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> Replicas:
    import capo_acm_pca.types.replica

    out: Replicas = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.replica.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Replicas) -> list:
    import capo_acm_pca.types.replica

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.replica.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> Replicas:
    import capo_acm_pca.types.replica

    out: Replicas = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.replica.deserialize_cbor(item))
    return out
