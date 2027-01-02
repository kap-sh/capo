"""Generated from Smithy shape ``com.amazonaws.codedeploy#RegistrationStatus``."""

from typing import Literal, TypeAlias

RegistrationStatus: TypeAlias = Literal[
    "Registered",
    "Deregistered",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegistrationStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RegistrationStatus) -> str:
    return value
