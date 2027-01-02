"""Generated from Smithy shape ``com.amazonaws.acmpca#CertificateAuthorities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm_pca.types.certificate_authority

CertificateAuthorities: TypeAlias = list[
    "capo_acm_pca.types.certificate_authority.CertificateAuthority"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CertificateAuthorities:
    import capo_acm_pca.types.certificate_authority

    out: CertificateAuthorities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm_pca.types.certificate_authority._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CertificateAuthorities:
    import capo_acm_pca.types.certificate_authority

    out: CertificateAuthorities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm_pca.types.certificate_authority._deserialize_cbor(item))
    return out
