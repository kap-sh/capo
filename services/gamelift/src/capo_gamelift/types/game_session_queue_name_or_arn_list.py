"""Generated from Smithy shape ``com.amazonaws.gamelift#GameSessionQueueNameOrArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.game_session_queue_name_or_arn

GameSessionQueueNameOrArnList: TypeAlias = list[
    "capo_gamelift.types.game_session_queue_name_or_arn.GameSessionQueueNameOrArn"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GameSessionQueueNameOrArnList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GameSessionQueueNameOrArnList) -> list:
    return list(value)
