"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationship``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_system_id
    import capo_fsx.types.lag_time_in_minutes
    import capo_fsx.types.lifecycle_transition_reason
    import capo_fsx.types.resource_arn
    import capo_fsx.types.snapmirror_destination
    import capo_fsx.types.snapmirror_exported_snapshot
    import capo_fsx.types.snapmirror_healthy
    import capo_fsx.types.snapmirror_relationship_id
    import capo_fsx.types.snapmirror_relationship_lifecycle
    import capo_fsx.types.snapmirror_relationship_policy
    import capo_fsx.types.snapmirror_relationship_state
    import capo_fsx.types.snapmirror_source
    import capo_fsx.types.snapmirror_transfer_schedule_name
    import capo_fsx.types.snapmirror_transfer_state
    import capo_fsx.types.snapmirror_unhealthy_reason
    import capo_fsx.types.tags
    import capo_fsx.types.throttle_in_kbps
    import capo_fsx.types.uuid


class SnapmirrorRelationship(TypedDict, closed=True):
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    snapmirror_relationship_id: NotRequired[
        "capo_fsx.types.snapmirror_relationship_id.SnapmirrorRelationshipId"
    ]
    """<p>The system-generated, unique ID of the SnapMirror relationship.</p>"""
    file_system_id: NotRequired["capo_fsx.types.file_system_id.FileSystemId"]
    """<p>The globally unique ID of the file system that the destination volume is on, assigned by Amazon FSx.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.snapmirror_relationship_lifecycle.SnapmirrorRelationshipLifecycle"
    ]
    """<p>The lifecycle status of the SnapMirror relationship can be one of the following:</p> <ul> <li> <p> <code>CREATED</code> – The SnapMirror relationship is fully available for use.</p> </li> <li> <p> <code>CREATING</code> – Amazon FSx is creating the SnapMirror relationship.</p> </li> <li> <p> <code>DELETING</code> – Amazon FSx is deleting the SnapMirror relationship.</p> </li> <li> <p> <code>FAILED</code> – Amazon FSx was unable to create the SnapMirror relationship.</p> </li> </ul>"""
    lifecycle_transition_reason: NotRequired[
        "capo_fsx.types.lifecycle_transition_reason.LifecycleTransitionReason"
    ]
    """<p>The reason why the SnapMirror relationship lifecycle status changed.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]
    source: NotRequired["capo_fsx.types.snapmirror_source.SnapmirrorSource"]
    """<p>The source endpoint of the SnapMirror relationship.</p>"""
    destination: NotRequired[
        "capo_fsx.types.snapmirror_destination.SnapmirrorDestination"
    ]
    """<p>The destination endpoint of the SnapMirror relationship.</p>"""
    snapmirror_policy: NotRequired[
        "capo_fsx.types.snapmirror_relationship_policy.SnapmirrorRelationshipPolicy"
    ]
    """<p>The SnapMirror policy that the SnapMirror relationship uses.</p>"""
    transfer_schedule: NotRequired[
        "capo_fsx.types.snapmirror_transfer_schedule_name.SnapmirrorTransferScheduleName"
    ]
    """<p>The name of the ONTAP schedule that determines when SnapMirror transfers data for the relationship. This schedule overrides the transfer schedule of the SnapMirror policy.</p>"""
    throttle_in_kbps: NotRequired["capo_fsx.types.throttle_in_kbps.ThrottleInKbps"]
    """<p>The maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data for the relationship. A value of <code>0</code> means that the bandwidth is unlimited. This value overrides the throttle of the SnapMirror policy.</p>"""
    state: NotRequired[
        "capo_fsx.types.snapmirror_relationship_state.SnapmirrorRelationshipState"
    ]
    """<p>The state of the SnapMirror relationship in ONTAP can be one of the following:</p> <ul> <li> <p> <code>UNINITIALIZED</code> – SnapMirror hasn't transferred the baseline copy of the source volume to the destination volume.</p> </li> <li> <p> <code>TRANSFERRING</code> – SnapMirror is transferring data to the destination volume.</p> </li> <li> <p> <code>SNAPMIRRORED</code> – SnapMirror transferred the baseline copy, and the destination volume receives updates from the source volume.</p> </li> <li> <p> <code>PAUSED</code> – SnapMirror transfers for the relationship are paused.</p> </li> <li> <p> <code>BROKEN_OFF</code> – The relationship is broken off, and the destination volume is writable. SnapMirror doesn't transfer data to the destination volume.</p> </li> </ul>"""
    healthy: NotRequired["capo_fsx.types.snapmirror_healthy.SnapmirrorHealthy"]
    """<p>Indicates whether ONTAP reports the SnapMirror relationship as healthy.</p>"""
    unhealthy_reason: NotRequired[
        "capo_fsx.types.snapmirror_unhealthy_reason.SnapmirrorUnhealthyReason"
    ]
    """<p>The reason that ONTAP reports for why the SnapMirror relationship is unhealthy, if <code>Healthy</code> is <code>false</code>.</p>"""
    lag_time_in_minutes: NotRequired[
        "capo_fsx.types.lag_time_in_minutes.LagTimeInMinutes"
    ]
    """<p>The time, in minutes, since ONTAP created the latest snapshot that SnapMirror transferred to the destination volume.</p>"""
    exported_snapshot: NotRequired[
        "capo_fsx.types.snapmirror_exported_snapshot.SnapmirrorExportedSnapshot"
    ]
    """<p>The latest snapshot that SnapMirror transferred to the destination volume.</p>"""
    transfer_state: NotRequired[
        "capo_fsx.types.snapmirror_transfer_state.SnapmirrorTransferState"
    ]
    """<p>The latest SnapMirror transfer for the relationship. If a transfer is in progress, this is the in-progress transfer. Otherwise, it's the most recently completed transfer.</p>"""
    uuid: NotRequired["capo_fsx.types.uuid.UUID"]
    """<p>The SnapMirror relationship's universally unique identifier (UUID).</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorRelationship) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "snapmirror_relationship_id" in value:
        out["SnapmirrorRelationshipId"] = value["snapmirror_relationship_id"]
    if "file_system_id" in value:
        out["FileSystemId"] = value["file_system_id"]
    if "lifecycle" in value:
        import capo_fsx.types.snapmirror_relationship_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.snapmirror_relationship_lifecycle.serialize_aws_json_1_1(
                value["lifecycle"]
            )
        )
    if "lifecycle_transition_reason" in value:
        import capo_fsx.types.lifecycle_transition_reason

        out["LifecycleTransitionReason"] = (
            capo_fsx.types.lifecycle_transition_reason.serialize_aws_json_1_1(
                value["lifecycle_transition_reason"]
            )
        )
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    if "source" in value:
        import capo_fsx.types.snapmirror_source

        out["Source"] = capo_fsx.types.snapmirror_source.serialize_aws_json_1_1(
            value["source"]
        )
    if "destination" in value:
        import capo_fsx.types.snapmirror_destination

        out["Destination"] = (
            capo_fsx.types.snapmirror_destination.serialize_aws_json_1_1(
                value["destination"]
            )
        )
    if "snapmirror_policy" in value:
        import capo_fsx.types.snapmirror_relationship_policy

        out["SnapmirrorPolicy"] = (
            capo_fsx.types.snapmirror_relationship_policy.serialize_aws_json_1_1(
                value["snapmirror_policy"]
            )
        )
    if "transfer_schedule" in value:
        out["TransferSchedule"] = value["transfer_schedule"]
    if "throttle_in_kbps" in value:
        out["ThrottleInKbps"] = value["throttle_in_kbps"]
    if "state" in value:
        import capo_fsx.types.snapmirror_relationship_state

        out["State"] = (
            capo_fsx.types.snapmirror_relationship_state.serialize_aws_json_1_1(
                value["state"]
            )
        )
    if "healthy" in value:
        out["Healthy"] = value["healthy"]
    if "unhealthy_reason" in value:
        out["UnhealthyReason"] = value["unhealthy_reason"]
    if "lag_time_in_minutes" in value:
        out["LagTimeInMinutes"] = value["lag_time_in_minutes"]
    if "exported_snapshot" in value:
        import capo_fsx.types.snapmirror_exported_snapshot

        out["ExportedSnapshot"] = (
            capo_fsx.types.snapmirror_exported_snapshot.serialize_aws_json_1_1(
                value["exported_snapshot"]
            )
        )
    if "transfer_state" in value:
        import capo_fsx.types.snapmirror_transfer_state

        out["TransferState"] = (
            capo_fsx.types.snapmirror_transfer_state.serialize_aws_json_1_1(
                value["transfer_state"]
            )
        )
    if "uuid" in value:
        out["UUID"] = value["uuid"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorRelationship:
    out: SnapmirrorRelationship = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("SnapmirrorRelationshipId") is not None:
        out["snapmirror_relationship_id"] = data["SnapmirrorRelationshipId"]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.snapmirror_relationship_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.snapmirror_relationship_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    if data.get("LifecycleTransitionReason") is not None:
        import capo_fsx.types.lifecycle_transition_reason

        out["lifecycle_transition_reason"] = (
            capo_fsx.types.lifecycle_transition_reason.deserialize_aws_json_1_1(
                data["LifecycleTransitionReason"]
            )
        )
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    if data.get("Source") is not None:
        import capo_fsx.types.snapmirror_source

        out["source"] = capo_fsx.types.snapmirror_source.deserialize_aws_json_1_1(
            data["Source"]
        )
    if data.get("Destination") is not None:
        import capo_fsx.types.snapmirror_destination

        out["destination"] = (
            capo_fsx.types.snapmirror_destination.deserialize_aws_json_1_1(
                data["Destination"]
            )
        )
    if data.get("SnapmirrorPolicy") is not None:
        import capo_fsx.types.snapmirror_relationship_policy

        out["snapmirror_policy"] = (
            capo_fsx.types.snapmirror_relationship_policy.deserialize_aws_json_1_1(
                data["SnapmirrorPolicy"]
            )
        )
    if data.get("TransferSchedule") is not None:
        out["transfer_schedule"] = data["TransferSchedule"]
    if data.get("ThrottleInKbps") is not None:
        out["throttle_in_kbps"] = data["ThrottleInKbps"]
    if data.get("State") is not None:
        import capo_fsx.types.snapmirror_relationship_state

        out["state"] = (
            capo_fsx.types.snapmirror_relationship_state.deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("Healthy") is not None:
        out["healthy"] = data["Healthy"]
    if data.get("UnhealthyReason") is not None:
        out["unhealthy_reason"] = data["UnhealthyReason"]
    if data.get("LagTimeInMinutes") is not None:
        out["lag_time_in_minutes"] = data["LagTimeInMinutes"]
    if data.get("ExportedSnapshot") is not None:
        import capo_fsx.types.snapmirror_exported_snapshot

        out["exported_snapshot"] = (
            capo_fsx.types.snapmirror_exported_snapshot.deserialize_aws_json_1_1(
                data["ExportedSnapshot"]
            )
        )
    if data.get("TransferState") is not None:
        import capo_fsx.types.snapmirror_transfer_state

        out["transfer_state"] = (
            capo_fsx.types.snapmirror_transfer_state.deserialize_aws_json_1_1(
                data["TransferState"]
            )
        )
    if data.get("UUID") is not None:
        out["uuid"] = data["UUID"]
    return out
