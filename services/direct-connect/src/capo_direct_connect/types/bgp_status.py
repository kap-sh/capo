"""Generated from Smithy shape ``com.amazonaws.directconnect#BGPStatus``."""

from typing import Literal, TypeAlias, cast

BGPStatus: TypeAlias = Literal[
    "up",
    "down",
    "unknown",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> BGPStatus:
    return cast(BGPStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> BGPStatus:
    return cast(BGPStatus, data)
