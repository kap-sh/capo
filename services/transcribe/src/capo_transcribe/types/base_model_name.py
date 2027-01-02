"""Generated from Smithy shape ``com.amazonaws.transcribe#BaseModelName``."""

from typing import Literal, TypeAlias, cast

BaseModelName: TypeAlias = Literal[
    "NarrowBand",
    "WideBand",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BaseModelName) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> BaseModelName:
    return cast(BaseModelName, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BaseModelName) -> str:
    return value


def _deserialize_cbor(data: str) -> BaseModelName:
    return cast(BaseModelName, data)
