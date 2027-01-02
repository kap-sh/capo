"""Generated from Smithy shape ``com.amazonaws.transcribe#Pronouns``."""

from typing import Literal, TypeAlias

Pronouns: TypeAlias = Literal[
    "HE_HIM",
    "SHE_HER",
    "THEY_THEM",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Pronouns) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Pronouns) -> str:
    return value
