"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaS3ObjectAcl``."""

from typing import Literal, TypeAlias, cast

"""Who can read the CRL object in its Amazon S3 bucket. For what each value means, see S3ObjectAcl in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaS3ObjectAcl: TypeAlias = Literal[
    "PUBLIC_READ",
    "BUCKET_OWNER_FULL_CONTROL",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaS3ObjectAcl) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaS3ObjectAcl:
    return cast(PrivateCaS3ObjectAcl, data)
