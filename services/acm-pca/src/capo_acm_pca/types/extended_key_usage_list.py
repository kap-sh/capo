"""Generated from Smithy shape ``com.amazonaws.acmpca#ExtendedKeyUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.extended_key_usage

ExtendedKeyUsageList: TypeAlias = list[
    "capo_acm_pca.types.extended_key_usage.ExtendedKeyUsage"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExtendedKeyUsageList) -> list:
    import capo_acm_pca.types.extended_key_usage

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.extended_key_usage._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExtendedKeyUsageList) -> list:
    import capo_acm_pca.types.extended_key_usage

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.extended_key_usage._serialize_cbor(item))
    return out
