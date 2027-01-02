"""Generated from Smithy shape ``com.amazonaws.gamelift#PlayerSessionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.player_session

PlayerSessionList: TypeAlias = list["capo_gamelift.types.player_session.PlayerSession"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PlayerSessionList:
    import capo_gamelift.types.player_session

    out: PlayerSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.player_session._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PlayerSessionList:
    import capo_gamelift.types.player_session

    out: PlayerSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.player_session._deserialize_cbor(item))
    return out


def _redact_sensitive(value: PlayerSessionList) -> list[Any]:
    import capo_gamelift.types.player_session

    return [
        capo_gamelift.types.player_session._redact_sensitive(item) for item in value
    ]
