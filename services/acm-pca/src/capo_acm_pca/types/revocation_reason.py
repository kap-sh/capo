"""Generated from Smithy shape ``com.amazonaws.acmpca#RevocationReason``."""

from typing import Literal, TypeAlias

RevocationReason: TypeAlias = Literal[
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
def _serialize_aws_json_1_1(value: RevocationReason) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RevocationReason) -> str:
    return value
