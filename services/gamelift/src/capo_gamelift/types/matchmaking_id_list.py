"""Generated from Smithy shape ``com.amazonaws.gamelift#MatchmakingIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.matchmaking_id_string_model

MatchmakingIdList: TypeAlias = list[
    "capo_gamelift.types.matchmaking_id_string_model.MatchmakingIdStringModel"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MatchmakingIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MatchmakingIdList) -> list:
    return list(value)
