"""Generated from Smithy shape ``com.amazonaws.deadline#GetVolumeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.created_at
    import capo_deadline.types.ebs_volume_type
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_id
    import capo_deadline.types.persistent_volume_iops
    import capo_deadline.types.persistent_volume_size_gi_b
    import capo_deadline.types.persistent_volume_throughput_mi_b
    import capo_deadline.types.string
    import capo_deadline.types.timestamp
    import capo_deadline.types.volume_id
    import capo_deadline.types.volume_state
    import capo_deadline.types.worker_id


class GetVolumeResponse(TypedDict, closed=True):
    volume_id: "capo_deadline.types.volume_id.VolumeId"
    """The volume ID."""
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the farm that contains the fleet."""
    fleet_id: "capo_deadline.types.fleet_id.FleetId"
    """The fleet ID of the fleet that contains the volume."""
    state: "capo_deadline.types.volume_state.VolumeState"
    """The state of the volume."""
    size_gi_b: "capo_deadline.types.persistent_volume_size_gi_b.PersistentVolumeSizeGiB"
    """The volume size in GiB."""
    availability_zone_id: "capo_deadline.types.string.String"
    """The Availability Zone ID of the volume."""
    attached_worker_id: NotRequired["capo_deadline.types.worker_id.WorkerId"]
    """The worker ID of the worker the volume is attached to."""
    volume_type: "capo_deadline.types.ebs_volume_type.EbsVolumeType"
    """The EBS volume type."""
    iops: NotRequired["capo_deadline.types.persistent_volume_iops.PersistentVolumeIops"]
    """The IOPS of the volume."""
    throughput_mi_b: NotRequired[
        "capo_deadline.types.persistent_volume_throughput_mi_b.PersistentVolumeThroughputMiB"
    ]
    """The throughput of the volume in MiB."""
    created_at: "capo_deadline.types.created_at.CreatedAt"
    """The date and time the resource was created."""
    last_assigned_at: NotRequired["capo_deadline.types.timestamp.Timestamp"]
    """The date and time the volume was last assigned to a worker."""
    last_released_at: NotRequired["capo_deadline.types.timestamp.Timestamp"]
    """The date and time the volume was last released from a worker."""
    expires_at: NotRequired["capo_deadline.types.timestamp.Timestamp"]
    """The date and time the volume expires and will be deleted."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVolumeResponse:
    out: GetVolumeResponse = {}  # type: ignore[typeddict-item]
    if data.get("volumeId") is not None:
        out["volume_id"] = data["volumeId"]
    else:
        out["volume_id"] = ""
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("fleetId") is not None:
        out["fleet_id"] = data["fleetId"]
    else:
        out["fleet_id"] = ""
    if data.get("state") is not None:
        import capo_deadline.types.volume_state

        out["state"] = capo_deadline.types.volume_state._deserialize_json(data["state"])
    else:
        import typing

        out["state"] = typing.cast("capo_deadline.types.volume_state.VolumeState", "")
    if data.get("sizeGiB") is not None:
        out["size_gi_b"] = data["sizeGiB"]
    else:
        out["size_gi_b"] = 0
    if data.get("availabilityZoneId") is not None:
        out["availability_zone_id"] = data["availabilityZoneId"]
    else:
        out["availability_zone_id"] = ""
    if data.get("attachedWorkerId") is not None:
        out["attached_worker_id"] = data["attachedWorkerId"]
    if data.get("volumeType") is not None:
        import capo_deadline.types.ebs_volume_type

        out["volume_type"] = capo_deadline.types.ebs_volume_type._deserialize_json(
            data["volumeType"]
        )
    else:
        import typing

        out["volume_type"] = typing.cast(
            "capo_deadline.types.ebs_volume_type.EbsVolumeType", ""
        )
    if data.get("iops") is not None:
        out["iops"] = data["iops"]
    if data.get("throughputMiB") is not None:
        out["throughput_mi_b"] = data["throughputMiB"]
    if data.get("createdAt") is not None:
        import capo_deadline.types.created_at

        out["created_at"] = capo_deadline.types.created_at._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("lastAssignedAt") is not None:
        import capo_deadline.types.timestamp

        out["last_assigned_at"] = capo_deadline.types.timestamp._deserialize_json(
            data["lastAssignedAt"]
        )
    if data.get("lastReleasedAt") is not None:
        import capo_deadline.types.timestamp

        out["last_released_at"] = capo_deadline.types.timestamp._deserialize_json(
            data["lastReleasedAt"]
        )
    if data.get("expiresAt") is not None:
        import capo_deadline.types.timestamp

        out["expires_at"] = capo_deadline.types.timestamp._deserialize_json(
            data["expiresAt"]
        )
    return out
