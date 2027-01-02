"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#DescribeTaskOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_snow_device_management.types.tag_map
    import capo_snow_device_management.types.target_list
    import capo_snow_device_management.types.task_description_string
    import capo_snow_device_management.types.task_state


class DescribeTaskOutput(TypedDict, closed=True):
    task_id: NotRequired["str"]
    """<p>The ID of the task.</p>"""
    task_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the task.</p>"""
    targets: NotRequired["capo_snow_device_management.types.target_list.TargetList"]
    """<p>The managed devices that the task was sent to.</p>"""
    state: NotRequired["capo_snow_device_management.types.task_state.TaskState"]
    """<p>The current state of the task.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>When the <code>CreateTask</code> operation was called.</p>"""
    last_updated_at: NotRequired["datetime.datetime"]
    """<p>When the state of the task was last updated.</p>"""
    completed_at: NotRequired["datetime.datetime"]
    """<p>When the task was completed.</p>"""
    description: NotRequired[
        "capo_snow_device_management.types.task_description_string.TaskDescriptionString"
    ]
    """<p>The description provided of the task and managed devices.</p>"""
    tags: NotRequired["capo_snow_device_management.types.tag_map.TagMap"]
    """<p>Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTaskOutput:
    out: DescribeTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("taskArn") is not None:
        out["task_arn"] = data["taskArn"]
    if data.get("targets") is not None:
        import capo_snow_device_management.types.target_list

        out["targets"] = (
            capo_snow_device_management.types.target_list._deserialize_json(
                data["targets"]
            )
        )
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("createdAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["created_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["last_updated_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedAt"]
            )
        )
    if data.get("completedAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["completed_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["completedAt"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("tags") is not None:
        import capo_snow_device_management.types.tag_map

        out["tags"] = capo_snow_device_management.types.tag_map._deserialize_json(
            data["tags"]
        )
    return out
