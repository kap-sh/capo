"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCertificateAuthorityUsageMode``."""

from typing import Literal, TypeAlias, cast

"""What certificates a certificate authority issues. For what each value means, see CertificateAuthorityUsageMode in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaCertificateAuthorityUsageMode: TypeAlias = Literal[
    "GENERAL_PURPOSE",
    "SHORT_LIVED_CERTIFICATE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaCertificateAuthorityUsageMode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaCertificateAuthorityUsageMode:
    return cast(PrivateCaCertificateAuthorityUsageMode, data)
