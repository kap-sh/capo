"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#Currency``."""

from typing import Literal, TypeAlias, cast

Currency: TypeAlias = Literal[
    "USD",
    "CNY",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> Currency:
    return cast(Currency, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> Currency:
    return cast(Currency, data)
