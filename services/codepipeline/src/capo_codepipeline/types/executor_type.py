"""Generated from Smithy shape ``com.amazonaws.codepipeline#ExecutorType``."""

from typing import Literal, TypeAlias, cast

ExecutorType: TypeAlias = Literal[
    "JobWorker",
    "Lambda",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExecutorType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ExecutorType:
    return cast(ExecutorType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExecutorType) -> str:
    return value


def _deserialize_cbor(data: str) -> ExecutorType:
    return cast(ExecutorType, data)
