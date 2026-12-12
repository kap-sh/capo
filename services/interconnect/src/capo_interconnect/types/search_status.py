"""Generated from Smithy shape ``com.amazonaws.interconnect#SearchStatus``."""

from typing import Literal, TypeAlias, cast

SearchStatus: TypeAlias = Literal[
    "PENDING",
    "PARTIAL",
    "COMPLETE",
    "FAILED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SearchStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> SearchStatus:
    return cast(SearchStatus, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchStatus) -> str:
    return value


def deserialize_cbor(data: str) -> SearchStatus:
    return cast(SearchStatus, data)
