"""Generated from Smithy shape ``com.amazonaws.gamelift#ResumeGameServerGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.game_server_group_actions
    import capo_gamelift.types.game_server_group_name_or_arn


class ResumeGameServerGroupInput(TypedDict, closed=True):
    game_server_group_name: NotRequired[
        "capo_gamelift.types.game_server_group_name_or_arn.GameServerGroupNameOrArn"
    ]
    """<p>A unique identifier for the game server group. Use either the name or ARN value.</p>"""
    resume_actions: NotRequired[
        "capo_gamelift.types.game_server_group_actions.GameServerGroupActions"
    ]
    """<p>The activity to resume for this game server group.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResumeGameServerGroupInput) -> dict:
    out: dict = {}
    if "game_server_group_name" in value:
        out["GameServerGroupName"] = value["game_server_group_name"]
    if "resume_actions" in value:
        import capo_gamelift.types.game_server_group_actions

        out["ResumeActions"] = (
            capo_gamelift.types.game_server_group_actions._serialize_aws_json_1_1(
                value["resume_actions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResumeGameServerGroupInput) -> dict:
    out: dict = {}
    if "game_server_group_name" in value:
        out["GameServerGroupName"] = value["game_server_group_name"]
    if "resume_actions" in value:
        import capo_gamelift.types.game_server_group_actions

        out["ResumeActions"] = (
            capo_gamelift.types.game_server_group_actions._serialize_cbor(
                value["resume_actions"]
            )
        )
    return out
