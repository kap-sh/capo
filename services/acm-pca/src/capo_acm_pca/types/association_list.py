"""Generated from Smithy shape ``com.amazonaws.acmpca#AssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.association

AssociationList: TypeAlias = list["capo_acm_pca.types.association.Association"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociationList) -> list:
    import capo_acm_pca.types.association

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.association.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> AssociationList:
    import capo_acm_pca.types.association

    out: AssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.association.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssociationList) -> list:
    import capo_acm_pca.types.association

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.association.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AssociationList:
    import capo_acm_pca.types.association

    out: AssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.association.deserialize_cbor(item))
    return out
