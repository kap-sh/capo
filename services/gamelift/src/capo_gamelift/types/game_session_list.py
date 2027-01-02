"""Generated from Smithy shape ``com.amazonaws.gamelift#GameSessionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.game_session

GameSessionList: TypeAlias = list["capo_gamelift.types.game_session.GameSession"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GameSessionList:
    import capo_gamelift.types.game_session

    out: GameSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_session._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> GameSessionList:
    import capo_gamelift.types.game_session

    out: GameSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_session._deserialize_cbor(item))
    return out


def _redact_sensitive(value: GameSessionList) -> list[Any]:
    import capo_gamelift.types.game_session

    return [capo_gamelift.types.game_session._redact_sensitive(item) for item in value]
