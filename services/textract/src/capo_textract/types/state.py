"""Generated from Smithy shape ``com.amazonaws.textract#State``."""

from typing import Literal, TypeAlias, cast

State: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: State) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> State:
    return cast(State, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: State) -> str:
    return value


def deserialize_cbor(data: str) -> State:
    return cast(State, data)
