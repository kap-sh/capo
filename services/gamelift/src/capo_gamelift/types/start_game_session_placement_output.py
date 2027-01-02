"""Generated from Smithy shape ``com.amazonaws.gamelift#StartGameSessionPlacementOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.game_session_placement


class StartGameSessionPlacementOutput(TypedDict, closed=True):
    game_session_placement: NotRequired[
        "capo_gamelift.types.game_session_placement.GameSessionPlacement"
    ]
    """<p>Object that describes the newly created game session placement. This object includes all the information provided in the request, as well as start/end time stamps and placement status. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartGameSessionPlacementOutput:
    out: StartGameSessionPlacementOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameSessionPlacement") is not None:
        import capo_gamelift.types.game_session_placement

        out["game_session_placement"] = (
            capo_gamelift.types.game_session_placement._deserialize_aws_json_1_1(
                data["GameSessionPlacement"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StartGameSessionPlacementOutput:
    out: StartGameSessionPlacementOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameSessionPlacement") is not None:
        import capo_gamelift.types.game_session_placement

        out["game_session_placement"] = (
            capo_gamelift.types.game_session_placement._deserialize_cbor(
                data["GameSessionPlacement"]
            )
        )
    return out


def _redact_sensitive(value: StartGameSessionPlacementOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "game_session_placement" in value:
        import capo_gamelift.types.game_session_placement

        out["game_session_placement"] = (
            capo_gamelift.types.game_session_placement._redact_sensitive(
                value["game_session_placement"]
            )
        )
    return out
