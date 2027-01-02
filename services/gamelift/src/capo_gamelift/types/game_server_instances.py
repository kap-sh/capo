"""Generated from Smithy shape ``com.amazonaws.gamelift#GameServerInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.game_server_instance

GameServerInstances: TypeAlias = list[
    "capo_gamelift.types.game_server_instance.GameServerInstance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GameServerInstances:
    import capo_gamelift.types.game_server_instance

    out: GameServerInstances = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.game_server_instance._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> GameServerInstances:
    import capo_gamelift.types.game_server_instance

    out: GameServerInstances = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_server_instance._deserialize_cbor(item))
    return out
