"""Generated from Smithy shape ``com.amazonaws.shield#Unit``."""

from typing import Literal, TypeAlias, cast

Unit: TypeAlias = Literal[
    "BITS",
    "BYTES",
    "PACKETS",
    "REQUESTS",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Unit:
    return cast(Unit, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> Unit:
    return cast(Unit, data)
