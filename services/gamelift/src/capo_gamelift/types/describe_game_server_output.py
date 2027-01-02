"""Generated from Smithy shape ``com.amazonaws.gamelift#DescribeGameServerOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.game_server


class DescribeGameServerOutput(TypedDict, closed=True):
    game_server: NotRequired["capo_gamelift.types.game_server.GameServer"]
    """<p>Object that describes the requested game server.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeGameServerOutput:
    out: DescribeGameServerOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameServer") is not None:
        import capo_gamelift.types.game_server

        out["game_server"] = capo_gamelift.types.game_server._deserialize_aws_json_1_1(
            data["GameServer"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeGameServerOutput:
    out: DescribeGameServerOutput = {}  # type: ignore[typeddict-item]
    if data.get("GameServer") is not None:
        import capo_gamelift.types.game_server

        out["game_server"] = capo_gamelift.types.game_server._deserialize_cbor(
            data["GameServer"]
        )
    return out


def _redact_sensitive(value: DescribeGameServerOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "game_server" in value:
        import capo_gamelift.types.game_server

        out["game_server"] = capo_gamelift.types.game_server._redact_sensitive(
            value["game_server"]
        )
    return out
