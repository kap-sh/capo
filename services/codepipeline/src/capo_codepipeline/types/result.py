"""Generated from Smithy shape ``com.amazonaws.codepipeline#Result``."""

from typing import Literal, TypeAlias, cast

Result: TypeAlias = Literal[
    "ROLLBACK",
    "FAIL",
    "RETRY",
    "SKIP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Result) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> Result:
    return cast(Result, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Result) -> str:
    return value


def _deserialize_cbor(data: str) -> Result:
    return cast(Result, data)
