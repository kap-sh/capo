"""Generated from Smithy shape ``com.amazonaws.gamelift#GameServers``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.game_server

GameServers: TypeAlias = list["capo_gamelift.types.game_server.GameServer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GameServers:
    import capo_gamelift.types.game_server

    out: GameServers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_server._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> GameServers:
    import capo_gamelift.types.game_server

    out: GameServers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_server._deserialize_cbor(item))
    return out


def _redact_sensitive(value: GameServers) -> list[Any]:
    import capo_gamelift.types.game_server

    return [capo_gamelift.types.game_server._redact_sensitive(item) for item in value]
