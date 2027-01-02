"""Generated from Smithy shape ``com.amazonaws.gamelift#BuildStatus``."""

from typing import Literal, TypeAlias, cast

BuildStatus: TypeAlias = Literal[
    "INITIALIZED",
    "READY",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BuildStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> BuildStatus:
    return cast(BuildStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BuildStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> BuildStatus:
    return cast(BuildStatus, data)
