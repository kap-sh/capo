"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaMetadataCertificateAuthorityStatus``."""

from typing import Literal, TypeAlias, cast

"""Where a certificate authority is in its lifecycle. For what each value means, see CertificateAuthorityStatus in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaMetadataCertificateAuthorityStatus: TypeAlias = Literal[
    "CREATING",
    "PENDING_CERTIFICATE",
    "ACTIVE",
    "DELETED",
    "DISABLED",
    "EXPIRED",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaMetadataCertificateAuthorityStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaMetadataCertificateAuthorityStatus:
    return cast(PrivateCaMetadataCertificateAuthorityStatus, data)
