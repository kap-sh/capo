"""Generated from Smithy shape ``com.amazonaws.acmpca#CertificatePolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.policy_information

CertificatePolicyList: TypeAlias = list[
    "capo_acm_pca.types.policy_information.PolicyInformation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificatePolicyList) -> list:
    import capo_acm_pca.types.policy_information

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.policy_information._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CertificatePolicyList) -> list:
    import capo_acm_pca.types.policy_information

    out: list = []
    for item in value:
        out.append(capo_acm_pca.types.policy_information._serialize_cbor(item))
    return out
