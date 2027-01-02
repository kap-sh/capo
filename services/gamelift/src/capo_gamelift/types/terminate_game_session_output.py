"""Generated from Smithy shape ``com.amazonaws.gamelift#TerminateGameSessionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.game_session


class TerminateGameSessionOutput(TypedDict, closed=True):
    game_session: NotRequired["capo_gamelift.types.game_session.GameSession"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TerminateGameSessionOutput:
    out: TerminateGameSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameSession") is not None:
        import capo_gamelift.types.game_session

        out["game_session"] = (
            capo_gamelift.types.game_session._deserialize_aws_json_1_1(
                data["GameSession"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TerminateGameSessionOutput:
    out: TerminateGameSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameSession") is not None:
        import capo_gamelift.types.game_session

        out["game_session"] = capo_gamelift.types.game_session._deserialize_cbor(
            data["GameSession"]
        )
    return out


def _redact_sensitive(value: TerminateGameSessionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "game_session" in value:
        import capo_gamelift.types.game_session

        out["game_session"] = capo_gamelift.types.game_session._redact_sensitive(
            value["game_session"]
        )
    return out
