"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCertificateAuthorityType``."""

from typing import Literal, TypeAlias, cast

"""Whether a certificate authority is a root or a subordinate. For what each value means, see CertificateAuthorityType in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaCertificateAuthorityType: TypeAlias = Literal[
    "ROOT",
    "SUBORDINATE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaCertificateAuthorityType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaCertificateAuthorityType:
    return cast(PrivateCaCertificateAuthorityType, data)
