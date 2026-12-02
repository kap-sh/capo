"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateStatus``."""

from typing import Literal, TypeAlias, cast

"""Where an AWS Certificate Manager (ACM) certificate is in its lifecycle. For what each value means, see CertificateStatus in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmCertificateStatus: TypeAlias = Literal[
    "PENDING_VALIDATION",
    "ISSUED",
    "INACTIVE",
    "EXPIRED",
    "VALIDATION_TIMED_OUT",
    "REVOKED",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmCertificateStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmCertificateStatus:
    return cast(AcmCertificateStatus, data)
