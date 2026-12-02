"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCertificateAuthorityStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of a certificate authority. For what each value means, see CertificateAuthorityStatus in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaCertificateAuthorityStatus: TypeAlias = Literal[
    "CREATING",
    "PENDING_CERTIFICATE",
    "ACTIVE",
    "DELETED",
    "DISABLED",
    "EXPIRED",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaCertificateAuthorityStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaCertificateAuthorityStatus:
    return cast(PrivateCaCertificateAuthorityStatus, data)
