"""Generated from Smithy shape ``com.amazonaws.gamelift#CreateGameSessionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.game_session


class CreateGameSessionOutput(TypedDict, closed=True):
    game_session: NotRequired["capo_gamelift.types.game_session.GameSession"]
    """<p>Object that describes the newly created game session record.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateGameSessionOutput:
    out: CreateGameSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameSession") is not None:
        import capo_gamelift.types.game_session

        out["game_session"] = (
            capo_gamelift.types.game_session._deserialize_aws_json_1_1(
                data["GameSession"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateGameSessionOutput:
    out: CreateGameSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameSession") is not None:
        import capo_gamelift.types.game_session

        out["game_session"] = capo_gamelift.types.game_session._deserialize_cbor(
            data["GameSession"]
        )
    return out


def _redact_sensitive(value: CreateGameSessionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "game_session" in value:
        import capo_gamelift.types.game_session

        out["game_session"] = capo_gamelift.types.game_session._redact_sensitive(
            value["game_session"]
        )
    return out
