"""Generated from Smithy shape ``com.amazonaws.mgn#PostLaunchActionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.iso8601_datetime_string
    import capo_mgn.types.post_launch_actions_launch_status_list


class PostLaunchActionsStatus(TypedDict, closed=True):
    ssm_agent_discovery_datetime: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Time where the AWS Systems Manager was detected as running on the Test or Cutover instance.</p>"""
    post_launch_actions_launch_status_list: NotRequired[
        "capo_mgn.types.post_launch_actions_launch_status_list.PostLaunchActionsLaunchStatusList"
    ]
    """<p>List of Post Launch Action status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PostLaunchActionsStatus:
    out: PostLaunchActionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("ssmAgentDiscoveryDatetime") is not None:
        out["ssm_agent_discovery_datetime"] = data["ssmAgentDiscoveryDatetime"]
    if data.get("postLaunchActionsLaunchStatusList") is not None:
        import capo_mgn.types.post_launch_actions_launch_status_list

        out["post_launch_actions_launch_status_list"] = (
            capo_mgn.types.post_launch_actions_launch_status_list._deserialize_json(
                data["postLaunchActionsLaunchStatusList"]
            )
        )
    return out
