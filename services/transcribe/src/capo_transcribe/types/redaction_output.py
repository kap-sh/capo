"""Generated from Smithy shape ``com.amazonaws.transcribe#RedactionOutput``."""

from typing import Literal, TypeAlias, cast

RedactionOutput: TypeAlias = Literal[
    "redacted",
    "redacted_and_unredacted",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RedactionOutput) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RedactionOutput:
    return cast(RedactionOutput, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RedactionOutput) -> str:
    return value


def _deserialize_cbor(data: str) -> RedactionOutput:
    return cast(RedactionOutput, data)
