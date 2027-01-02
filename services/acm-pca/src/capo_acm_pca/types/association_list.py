"""Generated from Smithy shape ``com.amazonaws.acmpca#AssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.association

AssociationList: TypeAlias = list["capo_acm_pca.types.association.Association"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssociationList:
    import capo_acm_pca.types.association

    out: AssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.association._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AssociationList:
    import capo_acm_pca.types.association

    out: AssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.association._deserialize_cbor(item))
    return out
