"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateType``."""

from typing import Literal, TypeAlias, cast

"""How AWS Certificate Manager (ACM) holds a certificate. For what each value means, see CertificateType in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmCertificateType: TypeAlias = Literal[
    "IMPORTED",
    "AMAZON_ISSUED",
    "PRIVATE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmCertificateType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmCertificateType:
    return cast(AcmCertificateType, data)
