"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ScanBy``."""

from typing import Literal, TypeAlias

ScanBy: TypeAlias = Literal[
    "TimestampDescending",
    "TimestampAscending",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ScanBy) -> str:
    return value


# --- awsQuery ser/de ---
def to_query_text(value: ScanBy) -> str:
    return value


def serialize_query(value: ScanBy, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, to_query_text(value)))


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ScanBy) -> str:
    return value
