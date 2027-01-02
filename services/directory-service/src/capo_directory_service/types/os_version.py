"""Generated from Smithy shape ``com.amazonaws.directoryservice#OSVersion``."""

from typing import Literal, TypeAlias, cast

OSVersion: TypeAlias = Literal[
    "SERVER_2012",
    "SERVER_2019",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OSVersion) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> OSVersion:
    return cast(OSVersion, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OSVersion) -> str:
    return value


def _deserialize_cbor(data: str) -> OSVersion:
    return cast(OSVersion, data)
