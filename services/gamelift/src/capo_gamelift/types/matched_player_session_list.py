"""Generated from Smithy shape ``com.amazonaws.gamelift#MatchedPlayerSessionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.matched_player_session

MatchedPlayerSessionList: TypeAlias = list[
    "capo_gamelift.types.matched_player_session.MatchedPlayerSession"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MatchedPlayerSessionList:
    import capo_gamelift.types.matched_player_session

    out: MatchedPlayerSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.matched_player_session._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MatchedPlayerSessionList:
    import capo_gamelift.types.matched_player_session

    out: MatchedPlayerSessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.matched_player_session._deserialize_cbor(item))
    return out


def _redact_sensitive(value: MatchedPlayerSessionList) -> list[Any]:
    import capo_gamelift.types.matched_player_session

    return [
        capo_gamelift.types.matched_player_session._redact_sensitive(item)
        for item in value
    ]
