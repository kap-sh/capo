"""Generated from Smithy shape ``com.amazonaws.acm#CertificateKeyPairOrigins``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.certificate_key_pair_origin

CertificateKeyPairOrigins: TypeAlias = list[
    "capo_acm.types.certificate_key_pair_origin.CertificateKeyPairOrigin"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateKeyPairOrigins) -> list:
    import capo_acm.types.certificate_key_pair_origin

    out: list = []
    for item in value:
        out.append(
            capo_acm.types.certificate_key_pair_origin._serialize_aws_json_1_1(item)
        )
    return out
