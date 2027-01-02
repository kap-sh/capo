"""Generated from Smithy shape ``com.amazonaws.gamelift#GameServerGroupActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.game_server_group_action

GameServerGroupActions: TypeAlias = list[
    "capo_gamelift.types.game_server_group_action.GameServerGroupAction"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GameServerGroupActions) -> list:
    import capo_gamelift.types.game_server_group_action

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.game_server_group_action._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> GameServerGroupActions:
    import capo_gamelift.types.game_server_group_action

    out: GameServerGroupActions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.game_server_group_action._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GameServerGroupActions) -> list:
    import capo_gamelift.types.game_server_group_action

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.game_server_group_action._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> GameServerGroupActions:
    import capo_gamelift.types.game_server_group_action

    out: GameServerGroupActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.game_server_group_action._deserialize_cbor(item))
    return out
