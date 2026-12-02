"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCertificateAuthorityRelationship``."""

from typing import Literal, TypeAlias, cast

"""How a certificate relates to an AWS Private Certificate Authority (AWS Private CA) certificate authority. Values can be added; clients must accept values they do not know."""
PrivateCaCertificateAuthorityRelationship: TypeAlias = Literal[
    "ISSUED_BY",
    "CA_CERTIFICATE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaCertificateAuthorityRelationship) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaCertificateAuthorityRelationship:
    return cast(PrivateCaCertificateAuthorityRelationship, data)
