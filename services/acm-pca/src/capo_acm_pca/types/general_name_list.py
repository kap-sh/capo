"""Generated from Smithy shape ``com.amazonaws.acmpca#GeneralNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.general_name

GeneralNameList: TypeAlias = list["capo_acm_pca.types.general_name.GeneralName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GeneralNameList) -> list:
    import capo_acm_pca.types.general_name

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.general_name._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GeneralNameList) -> list:
    import capo_acm_pca.types.general_name

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.general_name._serialize_cbor(item))
    return out
