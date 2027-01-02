"""Generated from Smithy shape ``com.amazonaws.outposts#StartCapacityTaskOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.asset_id
    import capo_outposts.types.capacity_task_failure
    import capo_outposts.types.capacity_task_id
    import capo_outposts.types.capacity_task_status
    import capo_outposts.types.dry_run
    import capo_outposts.types.instances_to_exclude
    import capo_outposts.types.iso8601_timestamp
    import capo_outposts.types.order_id
    import capo_outposts.types.outpost_id
    import capo_outposts.types.requested_instance_pools
    import capo_outposts.types.task_action_on_blocking_instances


class StartCapacityTaskOutput(TypedDict, closed=True):
    capacity_task_id: NotRequired["capo_outposts.types.capacity_task_id.CapacityTaskId"]
    """<p>ID of the capacity task that you want to start.</p>"""
    outpost_id: NotRequired["capo_outposts.types.outpost_id.OutpostId"]
    """<p>ID of the Outpost associated with the capacity task.</p>"""
    order_id: NotRequired["capo_outposts.types.order_id.OrderId"]
    """<p>ID of the Amazon Web Services Outposts order of the host associated with the capacity task.</p>"""
    asset_id: NotRequired["capo_outposts.types.asset_id.AssetId"]
    """<p>The ID of the asset. An Outpost asset can be a single server within an Outposts rack or an Outposts server configuration.</p>"""
    requested_instance_pools: NotRequired[
        "capo_outposts.types.requested_instance_pools.RequestedInstancePools"
    ]
    """<p>List of the instance pools requested in the specified capacity task.</p>"""
    instances_to_exclude: NotRequired[
        "capo_outposts.types.instances_to_exclude.InstancesToExclude"
    ]
    """<p>User-specified instances that must not be stopped in order to free up the capacity needed to run the capacity task.</p>"""
    dry_run: "capo_outposts.types.dry_run.DryRun"
    """<p>Results of the dry run showing if the specified capacity task is above or below the available instance capacity.</p>"""
    capacity_task_status: NotRequired[
        "capo_outposts.types.capacity_task_status.CapacityTaskStatus"
    ]
    """<p>Status of the specified capacity task.</p>"""
    failed: NotRequired["capo_outposts.types.capacity_task_failure.CapacityTaskFailure"]
    """<p>Reason that the specified capacity task failed.</p>"""
    creation_date: NotRequired["capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"]
    """<p>Date that the specified capacity task was created.</p>"""
    completion_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p>Date that the specified capacity task ran successfully.</p>"""
    last_modified_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p>Date that the specified capacity task was last modified.</p>"""
    task_action_on_blocking_instances: NotRequired[
        "capo_outposts.types.task_action_on_blocking_instances.TaskActionOnBlockingInstances"
    ]
    """<p>User-specified option in case an instance is blocking the capacity task from running.</p> <ul> <li> <p> <code>WAIT_FOR_EVACUATION</code> - Checks every 10 minutes over 48 hours to determine if instances have stopped and capacity is available to complete the task.</p> </li> <li> <p> <code>FAIL_TASK</code> - The capacity task fails.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartCapacityTaskOutput:
    out: StartCapacityTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("CapacityTaskId") is not None:
        out["capacity_task_id"] = data["CapacityTaskId"]
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    if data.get("OrderId") is not None:
        out["order_id"] = data["OrderId"]
    if data.get("AssetId") is not None:
        out["asset_id"] = data["AssetId"]
    if data.get("RequestedInstancePools") is not None:
        import capo_outposts.types.requested_instance_pools

        out["requested_instance_pools"] = (
            capo_outposts.types.requested_instance_pools._deserialize_json(
                data["RequestedInstancePools"]
            )
        )
    if data.get("InstancesToExclude") is not None:
        import capo_outposts.types.instances_to_exclude

        out["instances_to_exclude"] = (
            capo_outposts.types.instances_to_exclude._deserialize_json(
                data["InstancesToExclude"]
            )
        )
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    else:
        out["dry_run"] = False
    if data.get("CapacityTaskStatus") is not None:
        import capo_outposts.types.capacity_task_status

        out["capacity_task_status"] = (
            capo_outposts.types.capacity_task_status._deserialize_json(
                data["CapacityTaskStatus"]
            )
        )
    if data.get("Failed") is not None:
        import capo_outposts.types.capacity_task_failure

        out["failed"] = capo_outposts.types.capacity_task_failure._deserialize_json(
            data["Failed"]
        )
    if data.get("CreationDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["creation_date"] = capo_outposts.types.iso8601_timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("CompletionDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["completion_date"] = (
            capo_outposts.types.iso8601_timestamp._deserialize_json(
                data["CompletionDate"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["last_modified_date"] = (
            capo_outposts.types.iso8601_timestamp._deserialize_json(
                data["LastModifiedDate"]
            )
        )
    if data.get("TaskActionOnBlockingInstances") is not None:
        import capo_outposts.types.task_action_on_blocking_instances

        out["task_action_on_blocking_instances"] = (
            capo_outposts.types.task_action_on_blocking_instances._deserialize_json(
                data["TaskActionOnBlockingInstances"]
            )
        )
    return out
