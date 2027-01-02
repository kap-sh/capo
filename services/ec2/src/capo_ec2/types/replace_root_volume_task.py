"""Generated from Smithy shape ``com.amazonaws.ec2#ReplaceRootVolumeTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.image_id
    import capo_ec2.types.replace_root_volume_task_id
    import capo_ec2.types.replace_root_volume_task_state
    import capo_ec2.types.snapshot_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class ReplaceRootVolumeTask(TypedDict, closed=True):
    replace_root_volume_task_id: NotRequired[
        "capo_ec2.types.replace_root_volume_task_id.ReplaceRootVolumeTaskId"
    ]
    """<p>The ID of the root volume replacement task.</p>"""
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the instance for which the root volume replacement task was created.</p>"""
    task_state: NotRequired[
        "capo_ec2.types.replace_root_volume_task_state.ReplaceRootVolumeTaskState"
    ]
    """<p>The state of the task. The task can be in one of the following states:</p> <ul> <li> <p> <code>pending</code> - the replacement volume is being created.</p> </li> <li> <p> <code>in-progress</code> - the original volume is being detached and the replacement volume is being attached.</p> </li> <li> <p> <code>succeeded</code> - the replacement volume has been successfully attached to the instance and the instance is available.</p> </li> <li> <p> <code>failing</code> - the replacement task is in the process of failing.</p> </li> <li> <p> <code>failed</code> - the replacement task has failed but the original root volume is still attached.</p> </li> <li> <p> <code>failing-detached</code> - the replacement task is in the process of failing. The instance might have no root volume attached.</p> </li> <li> <p> <code>failed-detached</code> - the replacement task has failed and the instance has no root volume attached.</p> </li> </ul>"""
    start_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The time the task was started.</p>"""
    complete_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The time the task completed.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the task.</p>"""
    image_id: NotRequired["capo_ec2.types.image_id.ImageId"]
    """<p>The ID of the AMI used to create the replacement root volume.</p>"""
    snapshot_id: NotRequired["capo_ec2.types.snapshot_id.SnapshotId"]
    """<p>The ID of the snapshot used to create the replacement root volume.</p>"""
    delete_replaced_root_volume: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the original root volume is to be deleted after the root volume replacement task completes.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ReplaceRootVolumeTask:
    out: ReplaceRootVolumeTask = {}  # type: ignore[typeddict-item]
    child_replace_root_volume_task_id = el.find("replaceRootVolumeTaskId")
    if child_replace_root_volume_task_id is not None:
        out["replace_root_volume_task_id"] = str(
            child_replace_root_volume_task_id.text or ""
        )
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_task_state = el.find("taskState")
    if child_task_state is not None:
        import capo_ec2.types.replace_root_volume_task_state

        out["task_state"] = (
            capo_ec2.types.replace_root_volume_task_state._deserialize_ec2_query(
                child_task_state
            )
        )
    child_start_time = el.find("startTime")
    if child_start_time is not None:
        out["start_time"] = str(child_start_time.text or "")
    child_complete_time = el.find("completeTime")
    if child_complete_time is not None:
        out["complete_time"] = str(child_complete_time.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_image_id = el.find("imageId")
    if child_image_id is not None:
        out["image_id"] = str(child_image_id.text or "")
    child_snapshot_id = el.find("snapshotId")
    if child_snapshot_id is not None:
        out["snapshot_id"] = str(child_snapshot_id.text or "")
    child_delete_replaced_root_volume = el.find("deleteReplacedRootVolume")
    if child_delete_replaced_root_volume is not None:
        out["delete_replaced_root_volume"] = (
            child_delete_replaced_root_volume.text or ""
        ).lower() == "true"
    return out
