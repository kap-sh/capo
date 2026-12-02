"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateExport``."""

from typing import Literal, TypeAlias, cast

"""Whether a certificate can be exported. For what each value means, see CertificateExport in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmCertificateExport: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmCertificateExport) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmCertificateExport:
    return cast(AcmCertificateExport, data)
