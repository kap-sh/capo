"""Generated from Smithy shape ``com.amazonaws.gamelift#GameSessionQueueList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.game_session_queue

GameSessionQueueList: TypeAlias = list[
    "capo_gamelift.types.game_session_queue.GameSessionQueue"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GameSessionQueueList:
    import capo_gamelift.types.game_session_queue

    out: GameSessionQueueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.game_session_queue._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> GameSessionQueueList:
    import capo_gamelift.types.game_session_queue

    out: GameSessionQueueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_session_queue._deserialize_cbor(item))
    return out


def _redact_sensitive(value: GameSessionQueueList) -> list[Any]:
    import capo_gamelift.types.game_session_queue

    return [
        capo_gamelift.types.game_session_queue._redact_sensitive(item) for item in value
    ]
