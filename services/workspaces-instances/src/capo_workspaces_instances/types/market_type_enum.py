"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#MarketTypeEnum``."""

from typing import Literal, TypeAlias

MarketTypeEnum: TypeAlias = Literal[
    "spot",
    "capacity-block",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MarketTypeEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MarketTypeEnum) -> str:
    return value
