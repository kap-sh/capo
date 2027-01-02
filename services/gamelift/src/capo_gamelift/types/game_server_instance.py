"""Generated from Smithy shape ``com.amazonaws.gamelift#GameServerInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.game_server_group_arn
    import capo_gamelift.types.game_server_group_name
    import capo_gamelift.types.game_server_instance_id
    import capo_gamelift.types.game_server_instance_status


class GameServerInstance(TypedDict, closed=True):
    game_server_group_name: NotRequired[
        "capo_gamelift.types.game_server_group_name.GameServerGroupName"
    ]
    """<p>A developer-defined identifier for the game server group that includes the game server instance. The name is unique for each Region in each Amazon Web Services account.</p>"""
    game_server_group_arn: NotRequired[
        "capo_gamelift.types.game_server_group_arn.GameServerGroupArn"
    ]
    """<p>A generated unique identifier for the game server group that includes the game server instance. </p>"""
    instance_id: NotRequired[
        "capo_gamelift.types.game_server_instance_id.GameServerInstanceId"
    ]
    """<p>The unique identifier for the instance where the game server is running. This ID is available in the instance metadata. EC2 instance IDs use a 17-character format, for example: <code>i-1234567890abcdef0</code>.</p>"""
    instance_status: NotRequired[
        "capo_gamelift.types.game_server_instance_status.GameServerInstanceStatus"
    ]
    """<p>Current status of the game server instance</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GameServerInstance:
    out: GameServerInstance = {}  # type: ignore[typeddict-item]
    if data.get("GameServerGroupName") is not None:
        out["game_server_group_name"] = data["GameServerGroupName"]
    if data.get("GameServerGroupArn") is not None:
        out["game_server_group_arn"] = data["GameServerGroupArn"]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("InstanceStatus") is not None:
        import capo_gamelift.types.game_server_instance_status

        out["instance_status"] = (
            capo_gamelift.types.game_server_instance_status._deserialize_aws_json_1_1(
                data["InstanceStatus"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GameServerInstance:
    out: GameServerInstance = {}  # type: ignore[typeddict-item]
    if data.get("GameServerGroupName") is not None:
        out["game_server_group_name"] = data["GameServerGroupName"]
    if data.get("GameServerGroupArn") is not None:
        out["game_server_group_arn"] = data["GameServerGroupArn"]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("InstanceStatus") is not None:
        import capo_gamelift.types.game_server_instance_status

        out["instance_status"] = (
            capo_gamelift.types.game_server_instance_status._deserialize_cbor(
                data["InstanceStatus"]
            )
        )
    return out
