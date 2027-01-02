"""Generated from Smithy shape ``com.amazonaws.gamelift#DesiredPlayerSessionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.desired_player_session

DesiredPlayerSessionList: TypeAlias = list[
    "capo_gamelift.types.desired_player_session.DesiredPlayerSession"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DesiredPlayerSessionList) -> list:
    import capo_gamelift.types.desired_player_session

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.desired_player_session._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DesiredPlayerSessionList) -> list:
    import capo_gamelift.types.desired_player_session

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.desired_player_session._serialize_cbor(item))
    return out


def _redact_sensitive(value: DesiredPlayerSessionList) -> list[Any]:
    import capo_gamelift.types.desired_player_session

    return [
        capo_gamelift.types.desired_player_session._redact_sensitive(item)
        for item in value
    ]
