"""Generated from Smithy shape ``com.amazonaws.finspace#UpdateKxVolumeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.availability_zone_ids
    import capo_finspace.types.description
    import capo_finspace.types.kx_attached_clusters
    import capo_finspace.types.kx_az_mode
    import capo_finspace.types.kx_environment_id
    import capo_finspace.types.kx_nas1_configuration
    import capo_finspace.types.kx_volume_arn
    import capo_finspace.types.kx_volume_name
    import capo_finspace.types.kx_volume_status
    import capo_finspace.types.kx_volume_status_reason
    import capo_finspace.types.kx_volume_type
    import capo_finspace.types.timestamp


class UpdateKxVolumeResponse(TypedDict, closed=True):
    environment_id: NotRequired["capo_finspace.types.kx_environment_id.KxEnvironmentId"]
    """<p>A unique identifier for the kdb environment where you want to update the volume. </p>"""
    volume_name: NotRequired["capo_finspace.types.kx_volume_name.KxVolumeName"]
    """<p>A unique identifier for the volume that you want to update.</p>"""
    volume_type: NotRequired["capo_finspace.types.kx_volume_type.KxVolumeType"]
    """<p> The type of file system volume. Currently, FinSpace only supports <code>NAS_1</code> volume type. </p>"""
    volume_arn: NotRequired["capo_finspace.types.kx_volume_arn.KxVolumeArn"]
    """<p> The ARN identifier of the volume. </p>"""
    nas1_configuration: NotRequired[
        "capo_finspace.types.kx_nas1_configuration.KxNAS1Configuration"
    ]
    """<p> Specifies the configuration for the Network attached storage (NAS_1) file system volume.</p>"""
    status: NotRequired["capo_finspace.types.kx_volume_status.KxVolumeStatus"]
    """<p>The status of the volume.</p> <ul> <li> <p>CREATING – The volume creation is in progress.</p> </li> <li> <p>CREATE_FAILED – The volume creation has failed.</p> </li> <li> <p>ACTIVE – The volume is active.</p> </li> <li> <p>UPDATING – The volume is in the process of being updated.</p> </li> <li> <p>UPDATE_FAILED – The update action failed.</p> </li> <li> <p>UPDATED – The volume is successfully updated.</p> </li> <li> <p>DELETING – The volume is in the process of being deleted.</p> </li> <li> <p>DELETE_FAILED – The system failed to delete the volume.</p> </li> <li> <p>DELETED – The volume is successfully deleted.</p> </li> </ul>"""
    description: NotRequired["capo_finspace.types.description.Description"]
    """<p> The description for the volume. </p>"""
    status_reason: NotRequired[
        "capo_finspace.types.kx_volume_status_reason.KxVolumeStatusReason"
    ]
    """<p>The error message when a failed state occurs. </p>"""
    created_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p> The timestamp at which the volume was created in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    az_mode: NotRequired["capo_finspace.types.kx_az_mode.KxAzMode"]
    """<p>The number of availability zones you want to assign per volume. Currently, FinSpace only supports <code>SINGLE</code> for volumes. This places dataview in a single AZ.</p>"""
    availability_zone_ids: NotRequired[
        "capo_finspace.types.availability_zone_ids.AvailabilityZoneIds"
    ]
    """<p>The identifier of the availability zones.</p>"""
    last_modified_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The last time that the volume was updated in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    attached_clusters: NotRequired[
        "capo_finspace.types.kx_attached_clusters.KxAttachedClusters"
    ]
    """<p> Specifies the clusters that a volume is attached to. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateKxVolumeResponse:
    out: UpdateKxVolumeResponse = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("volumeName") is not None:
        out["volume_name"] = data["volumeName"]
    if data.get("volumeType") is not None:
        import capo_finspace.types.kx_volume_type

        out["volume_type"] = capo_finspace.types.kx_volume_type._deserialize_json(
            data["volumeType"]
        )
    if data.get("volumeArn") is not None:
        out["volume_arn"] = data["volumeArn"]
    if data.get("nas1Configuration") is not None:
        import capo_finspace.types.kx_nas1_configuration

        out["nas1_configuration"] = (
            capo_finspace.types.kx_nas1_configuration._deserialize_json(
                data["nas1Configuration"]
            )
        )
    if data.get("status") is not None:
        import capo_finspace.types.kx_volume_status

        out["status"] = capo_finspace.types.kx_volume_status._deserialize_json(
            data["status"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("createdTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["created_timestamp"] = capo_finspace.types.timestamp._deserialize_json(
            data["createdTimestamp"]
        )
    if data.get("azMode") is not None:
        import capo_finspace.types.kx_az_mode

        out["az_mode"] = capo_finspace.types.kx_az_mode._deserialize_json(
            data["azMode"]
        )
    if data.get("availabilityZoneIds") is not None:
        import capo_finspace.types.availability_zone_ids

        out["availability_zone_ids"] = (
            capo_finspace.types.availability_zone_ids._deserialize_json(
                data["availabilityZoneIds"]
            )
        )
    if data.get("lastModifiedTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["last_modified_timestamp"] = (
            capo_finspace.types.timestamp._deserialize_json(
                data["lastModifiedTimestamp"]
            )
        )
    if data.get("attachedClusters") is not None:
        import capo_finspace.types.kx_attached_clusters

        out["attached_clusters"] = (
            capo_finspace.types.kx_attached_clusters._deserialize_json(
                data["attachedClusters"]
            )
        )
    return out
