"""Generated from Smithy shape ``com.amazonaws.gamelift#GameServerUtilizationStatus``."""

from typing import Literal, TypeAlias, cast

GameServerUtilizationStatus: TypeAlias = Literal[
    "AVAILABLE",
    "UTILIZED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GameServerUtilizationStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> GameServerUtilizationStatus:
    return cast(GameServerUtilizationStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GameServerUtilizationStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> GameServerUtilizationStatus:
    return cast(GameServerUtilizationStatus, data)
