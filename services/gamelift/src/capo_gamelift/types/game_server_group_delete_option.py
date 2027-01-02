"""Generated from Smithy shape ``com.amazonaws.gamelift#GameServerGroupDeleteOption``."""

from typing import Literal, TypeAlias

GameServerGroupDeleteOption: TypeAlias = Literal[
    "SAFE_DELETE",
    "FORCE_DELETE",
    "RETAIN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GameServerGroupDeleteOption) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GameServerGroupDeleteOption) -> str:
    return value
