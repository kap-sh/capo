"""Generated from Smithy shape ``com.amazonaws.codeconnections#ResourceSyncAttempt``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codeconnections.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codeconnections.types.resource_sync_event_list
    import capo_codeconnections.types.resource_sync_status
    import capo_codeconnections.types.revision
    import capo_codeconnections.types.target
    import capo_codeconnections.types.timestamp


class ResourceSyncAttempt(TypedDict, closed=True):
    events: "capo_codeconnections.types.resource_sync_event_list.ResourceSyncEventList"
    """<p>The events related to a resource sync attempt.</p>"""
    initial_revision: "capo_codeconnections.types.revision.Revision"
    """<p>The current state of the resource as defined in the resource's <code>config-file</code> in the linked repository.</p>"""
    started_at: "capo_codeconnections.types.timestamp.Timestamp"
    """<p>The start time for a resource sync attempt.</p>"""
    status: "capo_codeconnections.types.resource_sync_status.ResourceSyncStatus"
    """<p>The status for a resource sync attempt. The follow are valid statuses:</p> <ul> <li> <p>SYNC-INITIATED - A resource sync attempt has been created and will begin soon.</p> </li> <li> <p>SYNCING - Syncing has started and work is being done to reconcile state.</p> </li> <li> <p>SYNCED - Syncing has completed successfully.</p> </li> <li> <p>SYNC_FAILED - A resource sync attempt has failed.</p> </li> </ul>"""
    target_revision: "capo_codeconnections.types.revision.Revision"
    """<p>The desired state of the resource as defined in the resource's <code>config-file</code> in the linked repository. Git sync attempts to update the resource to this state.</p>"""
    target: "capo_codeconnections.types.target.Target"
    """<p>The name of the Amazon Web Services resource that is attempted to be synchronized.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ResourceSyncAttempt:
    out: ResourceSyncAttempt = {}  # type: ignore[typeddict-item]
    if data.get("Events") is not None:
        import capo_codeconnections.types.resource_sync_event_list

        out["events"] = (
            capo_codeconnections.types.resource_sync_event_list._deserialize_aws_json_1_0(
                data["Events"]
            )
        )
    else:
        out["events"] = []
    if data.get("InitialRevision") is not None:
        import capo_codeconnections.types.revision

        out["initial_revision"] = (
            capo_codeconnections.types.revision._deserialize_aws_json_1_0(
                data["InitialRevision"]
            )
        )
    else:
        raise DeserializationError("ResourceSyncAttempt.initial_revision required")
    if data.get("StartedAt") is not None:
        import capo_codeconnections.types.timestamp

        out["started_at"] = (
            capo_codeconnections.types.timestamp._deserialize_aws_json_1_0(
                data["StartedAt"]
            )
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Status") is not None:
        import capo_codeconnections.types.resource_sync_status

        out["status"] = (
            capo_codeconnections.types.resource_sync_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_codeconnections.types.resource_sync_status.ResourceSyncStatus", ""
        )
    if data.get("TargetRevision") is not None:
        import capo_codeconnections.types.revision

        out["target_revision"] = (
            capo_codeconnections.types.revision._deserialize_aws_json_1_0(
                data["TargetRevision"]
            )
        )
    else:
        raise DeserializationError("ResourceSyncAttempt.target_revision required")
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    else:
        out["target"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResourceSyncAttempt:
    out: ResourceSyncAttempt = {}  # type: ignore[typeddict-item]
    if data.get("Events") is not None:
        import capo_codeconnections.types.resource_sync_event_list

        out["events"] = (
            capo_codeconnections.types.resource_sync_event_list._deserialize_cbor(
                data["Events"]
            )
        )
    else:
        out["events"] = []
    if data.get("InitialRevision") is not None:
        import capo_codeconnections.types.revision

        out["initial_revision"] = capo_codeconnections.types.revision._deserialize_cbor(
            data["InitialRevision"]
        )
    else:
        raise DeserializationError("ResourceSyncAttempt.initial_revision required")
    if data.get("StartedAt") is not None:
        import capo_codeconnections.types.timestamp

        out["started_at"] = capo_codeconnections.types.timestamp._deserialize_cbor(
            data["StartedAt"]
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Status") is not None:
        import capo_codeconnections.types.resource_sync_status

        out["status"] = (
            capo_codeconnections.types.resource_sync_status._deserialize_cbor(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_codeconnections.types.resource_sync_status.ResourceSyncStatus", ""
        )
    if data.get("TargetRevision") is not None:
        import capo_codeconnections.types.revision

        out["target_revision"] = capo_codeconnections.types.revision._deserialize_cbor(
            data["TargetRevision"]
        )
    else:
        raise DeserializationError("ResourceSyncAttempt.target_revision required")
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    else:
        out["target"] = ""
    return out
