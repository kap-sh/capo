"""Generated from Smithy shape ``com.amazonaws.gamelift#GameServerHealthCheck``."""

from typing import Literal, TypeAlias

GameServerHealthCheck: TypeAlias = Literal["HEALTHY",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GameServerHealthCheck) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GameServerHealthCheck) -> str:
    return value
