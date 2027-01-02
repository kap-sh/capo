"""Generated from Smithy shape ``com.amazonaws.health#EventPersona``."""

from typing import Literal, TypeAlias, cast

EventPersona: TypeAlias = Literal[
    "OPERATIONS",
    "SECURITY",
    "BILLING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventPersona) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> EventPersona:
    return cast(EventPersona, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EventPersona) -> str:
    return value


def _deserialize_cbor(data: str) -> EventPersona:
    return cast(EventPersona, data)
