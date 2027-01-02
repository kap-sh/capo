"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxDataviewResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.availability_zone_id
    import capo_finspace.types.boolean_value
    import capo_finspace.types.changeset_id
    import capo_finspace.types.database_name
    import capo_finspace.types.description
    import capo_finspace.types.environment_id
    import capo_finspace.types.kx_az_mode
    import capo_finspace.types.kx_dataview_active_version_list
    import capo_finspace.types.kx_dataview_name
    import capo_finspace.types.kx_dataview_segment_configuration_list
    import capo_finspace.types.kx_dataview_status
    import capo_finspace.types.kx_dataview_status_reason
    import capo_finspace.types.timestamp


class GetKxDataviewResponse(TypedDict, closed=True):
    database_name: NotRequired["capo_finspace.types.database_name.DatabaseName"]
    """<p> The name of the database where you created the dataview.</p>"""
    dataview_name: NotRequired["capo_finspace.types.kx_dataview_name.KxDataviewName"]
    """<p>A unique identifier for the dataview.</p>"""
    az_mode: NotRequired["capo_finspace.types.kx_az_mode.KxAzMode"]
    """<p>The number of availability zones you want to assign per volume. Currently, FinSpace only supports <code>SINGLE</code> for volumes. This places dataview in a single AZ.</p>"""
    availability_zone_id: NotRequired[
        "capo_finspace.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p> The identifier of the availability zones. </p>"""
    changeset_id: NotRequired["capo_finspace.types.changeset_id.ChangesetId"]
    """<p> A unique identifier of the changeset that you want to use to ingest data. </p>"""
    segment_configurations: NotRequired[
        "capo_finspace.types.kx_dataview_segment_configuration_list.KxDataviewSegmentConfigurationList"
    ]
    """<p> The configuration that contains the database path of the data that you want to place on each selected volume. Each segment must have a unique database path for each volume. If you do not explicitly specify any database path for a volume, they are accessible from the cluster through the default S3/object store segment. </p>"""
    active_versions: NotRequired[
        "capo_finspace.types.kx_dataview_active_version_list.KxDataviewActiveVersionList"
    ]
    """<p> The current active changeset versions of the database on the given dataview. </p>"""
    description: NotRequired["capo_finspace.types.description.Description"]
    """<p>A description of the dataview.</p>"""
    auto_update: "capo_finspace.types.boolean_value.booleanValue"
    """<p>The option to specify whether you want to apply all the future additions and corrections automatically to the dataview when new changesets are ingested. The default value is false.</p>"""
    read_write: "capo_finspace.types.boolean_value.booleanValue"
    """<p>Returns True if the dataview is created as writeable and False otherwise. </p>"""
    environment_id: NotRequired["capo_finspace.types.environment_id.EnvironmentId"]
    """<p>A unique identifier for the kdb environment, from where you want to retrieve the dataview details.</p>"""
    created_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the dataview was created in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    last_modified_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p> The last time that the dataview was updated in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000. </p>"""
    status: NotRequired["capo_finspace.types.kx_dataview_status.KxDataviewStatus"]
    """<p> The status of dataview creation.</p> <ul> <li> <p> <code>CREATING</code> – The dataview creation is in progress.</p> </li> <li> <p> <code>UPDATING</code> – The dataview is in the process of being updated.</p> </li> <li> <p> <code>ACTIVE</code> – The dataview is active.</p> </li> </ul>"""
    status_reason: NotRequired[
        "capo_finspace.types.kx_dataview_status_reason.KxDataviewStatusReason"
    ]
    """<p> The error message when a failed state occurs. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetKxDataviewResponse:
    out: GetKxDataviewResponse = {}  # type: ignore[typeddict-item]
    if data.get("databaseName") is not None:
        out["database_name"] = data["databaseName"]
    if data.get("dataviewName") is not None:
        out["dataview_name"] = data["dataviewName"]
    if data.get("azMode") is not None:
        import capo_finspace.types.kx_az_mode

        out["az_mode"] = capo_finspace.types.kx_az_mode._deserialize_json(
            data["azMode"]
        )
    if data.get("availabilityZoneId") is not None:
        out["availability_zone_id"] = data["availabilityZoneId"]
    if data.get("changesetId") is not None:
        out["changeset_id"] = data["changesetId"]
    if data.get("segmentConfigurations") is not None:
        import capo_finspace.types.kx_dataview_segment_configuration_list

        out["segment_configurations"] = (
            capo_finspace.types.kx_dataview_segment_configuration_list._deserialize_json(
                data["segmentConfigurations"]
            )
        )
    if data.get("activeVersions") is not None:
        import capo_finspace.types.kx_dataview_active_version_list

        out["active_versions"] = (
            capo_finspace.types.kx_dataview_active_version_list._deserialize_json(
                data["activeVersions"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("autoUpdate") is not None:
        out["auto_update"] = data["autoUpdate"]
    else:
        out["auto_update"] = False
    if data.get("readWrite") is not None:
        out["read_write"] = data["readWrite"]
    else:
        out["read_write"] = False
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("createdTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["created_timestamp"] = capo_finspace.types.timestamp._deserialize_json(
            data["createdTimestamp"]
        )
    if data.get("lastModifiedTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["last_modified_timestamp"] = (
            capo_finspace.types.timestamp._deserialize_json(
                data["lastModifiedTimestamp"]
            )
        )
    if data.get("status") is not None:
        import capo_finspace.types.kx_dataview_status

        out["status"] = capo_finspace.types.kx_dataview_status._deserialize_json(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
