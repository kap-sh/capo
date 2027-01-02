"""Generated from Smithy shape ``com.amazonaws.translate#Brevity``."""

from typing import Literal, TypeAlias, cast

Brevity: TypeAlias = Literal["ON",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Brevity) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> Brevity:
    return cast(Brevity, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Brevity) -> str:
    return value


def _deserialize_cbor(data: str) -> Brevity:
    return cast(Brevity, data)
