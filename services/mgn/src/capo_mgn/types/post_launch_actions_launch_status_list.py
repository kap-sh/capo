"""Generated from Smithy shape ``com.amazonaws.mgn#PostLaunchActionsLaunchStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.job_post_launch_actions_launch_status

PostLaunchActionsLaunchStatusList: TypeAlias = list[
    "capo_mgn.types.job_post_launch_actions_launch_status.JobPostLaunchActionsLaunchStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PostLaunchActionsLaunchStatusList:
    import capo_mgn.types.job_post_launch_actions_launch_status

    out: PostLaunchActionsLaunchStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.job_post_launch_actions_launch_status._deserialize_json(item)
        )
    return out
