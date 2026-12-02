"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaRevocationReason``."""

from typing import Literal, TypeAlias, cast

"""Why a certificate is revoked. For what each value means, see RevocationReason in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaRevocationReason: TypeAlias = Literal[
    "UNSPECIFIED",
    "KEY_COMPROMISE",
    "CERTIFICATE_AUTHORITY_COMPROMISE",
    "AFFILIATION_CHANGED",
    "SUPERSEDED",
    "CESSATION_OF_OPERATION",
    "PRIVILEGE_WITHDRAWN",
    "A_A_COMPROMISE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PrivateCaRevocationReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PrivateCaRevocationReason:
    return cast(PrivateCaRevocationReason, data)
