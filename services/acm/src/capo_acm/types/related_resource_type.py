"""Generated from Smithy shape ``com.amazonaws.acm#RelatedResourceType``."""

from typing import Literal, TypeAlias, cast

"""The type of an AWS Certificate Manager (ACM) or AWS Private Certificate Authority (AWS Private CA) resource that a certificate maps to. Values can be added; clients must accept values they do not know."""
RelatedResourceType: TypeAlias = Literal[
    "ACM_CERTIFICATE",
    "PCA_CERTIFICATE",
    "PCA_CERTIFICATE_AUTHORITY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RelatedResourceType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RelatedResourceType:
    return cast(RelatedResourceType, data)
