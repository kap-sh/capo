"""Generated from Smithy shape ``com.amazonaws.acm#AcmMetadataCertificateExport``."""

from typing import Literal, TypeAlias, cast

"""Whether a certificate can be exported. For what each value means, see CertificateExport in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmMetadataCertificateExport: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmMetadataCertificateExport) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmMetadataCertificateExport:
    return cast(AcmMetadataCertificateExport, data)
