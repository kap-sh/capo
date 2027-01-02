"""Generated from Smithy shape ``com.amazonaws.pi#Severity``."""

from typing import Literal, TypeAlias, cast

Severity: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Severity:
    return cast(Severity, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> Severity:
    return cast(Severity, data)
