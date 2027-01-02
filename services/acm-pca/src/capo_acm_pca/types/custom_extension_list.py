"""Generated from Smithy shape ``com.amazonaws.acmpca#CustomExtensionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.custom_extension

CustomExtensionList: TypeAlias = list[
    "capo_acm_pca.types.custom_extension.CustomExtension"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomExtensionList) -> list:
    import capo_acm_pca.types.custom_extension

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.custom_extension._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomExtensionList) -> list:
    import capo_acm_pca.types.custom_extension

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.custom_extension._serialize_cbor(item))
    return out
