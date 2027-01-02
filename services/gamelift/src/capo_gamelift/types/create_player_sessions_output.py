"""Generated from Smithy shape ``com.amazonaws.gamelift#CreatePlayerSessionsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.player_session_list


class CreatePlayerSessionsOutput(TypedDict, closed=True):
    player_sessions: NotRequired[
        "capo_gamelift.types.player_session_list.PlayerSessionList"
    ]
    """<p>A collection of player session objects created for the added players.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePlayerSessionsOutput:
    out: CreatePlayerSessionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("PlayerSessions") is not None:
        import capo_gamelift.types.player_session_list

        out["player_sessions"] = (
            capo_gamelift.types.player_session_list._deserialize_aws_json_1_1(
                data["PlayerSessions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreatePlayerSessionsOutput:
    out: CreatePlayerSessionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("PlayerSessions") is not None:
        import capo_gamelift.types.player_session_list

        out["player_sessions"] = (
            capo_gamelift.types.player_session_list._deserialize_cbor(
                data["PlayerSessions"]
            )
        )
    return out


def _redact_sensitive(value: CreatePlayerSessionsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "player_sessions" in value:
        import capo_gamelift.types.player_session_list

        out["player_sessions"] = (
            capo_gamelift.types.player_session_list._redact_sensitive(
                value["player_sessions"]
            )
        )
    return out
