"""Generated from Smithy shape ``com.amazonaws.acmpca#PolicyQualifierInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.policy_qualifier_info

PolicyQualifierInfoList: TypeAlias = list[
    "capo_acm_pca.types.policy_qualifier_info.PolicyQualifierInfo"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PolicyQualifierInfoList) -> list:
    import capo_acm_pca.types.policy_qualifier_info

    out: list = []
    for item in value:
        out.append(
            capo_acm_pca.types.policy_qualifier_info._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PolicyQualifierInfoList) -> list:
    import capo_acm_pca.types.policy_qualifier_info

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.policy_qualifier_info._serialize_cbor(item))
    return out
