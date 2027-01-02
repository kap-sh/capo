"""Generated from Smithy shape ``com.amazonaws.servicediscovery#RecordType``."""

from typing import Literal, TypeAlias, cast

RecordType: TypeAlias = Literal[
    "SRV",
    "A",
    "AAAA",
    "CNAME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecordType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RecordType:
    return cast(RecordType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RecordType) -> str:
    return value


def _deserialize_cbor(data: str) -> RecordType:
    return cast(RecordType, data)
