"""Generated from Smithy shape ``com.amazonaws.acm#AcmRevocationReason``."""

from typing import Literal, TypeAlias, cast

"""Why a certificate is revoked. For what each value means, see RevocationReason in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmRevocationReason: TypeAlias = Literal[
    "UNSPECIFIED",
    "KEY_COMPROMISE",
    "CA_COMPROMISE",
    "AFFILIATION_CHANGED",
    "SUPERCEDED",
    "SUPERSEDED",
    "CESSATION_OF_OPERATION",
    "CERTIFICATE_HOLD",
    "REMOVE_FROM_CRL",
    "PRIVILEGE_WITHDRAWN",
    "A_A_COMPROMISE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmRevocationReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmRevocationReason:
    return cast(AcmRevocationReason, data)
