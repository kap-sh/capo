"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ScanBy``."""

from typing import Literal, TypeAlias

ScanBy: TypeAlias = Literal[
    "TimestampDescending",
    "TimestampAscending",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ScanBy) -> str:
    return value


# --- awsQuery ser/de ---
def _to_query_text(value: ScanBy) -> str:
    return value


def _serialize_query(value: ScanBy, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, _to_query_text(value)))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ScanBy) -> str:
    return value
