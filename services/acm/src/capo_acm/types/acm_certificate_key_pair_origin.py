"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateKeyPairOrigin``."""

from typing import Literal, TypeAlias, cast

"""Where a certificate's key pair came from. For what each value means, see CertificateKeyPairOrigin in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmCertificateKeyPairOrigin: TypeAlias = Literal[
    "AWS_MANAGED",
    "ACME",
    "CUSTOMER_PROVIDED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmCertificateKeyPairOrigin) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmCertificateKeyPairOrigin:
    return cast(AcmCertificateKeyPairOrigin, data)
