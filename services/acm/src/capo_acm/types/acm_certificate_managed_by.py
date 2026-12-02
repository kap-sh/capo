"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateManagedBy``."""

from typing import Literal, TypeAlias, cast

"""The service that manages a certificate. For what each value means, see CertificateManagedBy in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmCertificateManagedBy: TypeAlias = Literal["CLOUDFRONT",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmCertificateManagedBy) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmCertificateManagedBy:
    return cast(AcmCertificateManagedBy, data)
