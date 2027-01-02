"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CollectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.collector_health_check
    import capo_database_migration_service.types.inventory_data
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.version_status


class CollectorResponse(TypedDict, closed=True):
    collector_referenced_id: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The reference ID of the Fleet Advisor collector.</p>"""
    collector_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of the Fleet Advisor collector .</p>"""
    collector_version: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The version of your Fleet Advisor collector, in semantic versioning format, for example <code>1.0.2</code> </p>"""
    version_status: NotRequired[
        "capo_database_migration_service.types.version_status.VersionStatus"
    ]
    """<p>Whether the collector version is up to date.</p>"""
    description: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>A summary description of the Fleet Advisor collector.</p>"""
    s3_bucket_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The Amazon S3 bucket that the Fleet Advisor collector uses to store inventory metadata.</p>"""
    service_access_role_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The IAM role that grants permissions to access the specified Amazon S3 bucket.</p>"""
    collector_health_check: NotRequired[
        "capo_database_migration_service.types.collector_health_check.CollectorHealthCheck"
    ]
    last_data_received: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The timestamp of the last time the collector received data, in the following format: <code>2022-01-24T19:04:02.596113Z</code> </p>"""
    registered_date: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The timestamp when DMS registered the collector, in the following format: <code>2022-01-24T19:04:02.596113Z</code> </p>"""
    created_date: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The timestamp when you created the collector, in the following format: <code>2022-01-24T19:04:02.596113Z</code> </p>"""
    modified_date: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The timestamp when DMS last modified the collector, in the following format: <code>2022-01-24T19:04:02.596113Z</code> </p>"""
    inventory_data: NotRequired[
        "capo_database_migration_service.types.inventory_data.InventoryData"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CollectorResponse:
    out: CollectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("CollectorReferencedId") is not None:
        out["collector_referenced_id"] = data["CollectorReferencedId"]
    if data.get("CollectorName") is not None:
        out["collector_name"] = data["CollectorName"]
    if data.get("CollectorVersion") is not None:
        out["collector_version"] = data["CollectorVersion"]
    if data.get("VersionStatus") is not None:
        import capo_database_migration_service.types.version_status

        out["version_status"] = (
            capo_database_migration_service.types.version_status._deserialize_aws_json_1_1(
                data["VersionStatus"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    if data.get("ServiceAccessRoleArn") is not None:
        out["service_access_role_arn"] = data["ServiceAccessRoleArn"]
    if data.get("CollectorHealthCheck") is not None:
        import capo_database_migration_service.types.collector_health_check

        out["collector_health_check"] = (
            capo_database_migration_service.types.collector_health_check._deserialize_aws_json_1_1(
                data["CollectorHealthCheck"]
            )
        )
    if data.get("LastDataReceived") is not None:
        out["last_data_received"] = data["LastDataReceived"]
    if data.get("RegisteredDate") is not None:
        out["registered_date"] = data["RegisteredDate"]
    if data.get("CreatedDate") is not None:
        out["created_date"] = data["CreatedDate"]
    if data.get("ModifiedDate") is not None:
        out["modified_date"] = data["ModifiedDate"]
    if data.get("InventoryData") is not None:
        import capo_database_migration_service.types.inventory_data

        out["inventory_data"] = (
            capo_database_migration_service.types.inventory_data._deserialize_aws_json_1_1(
                data["InventoryData"]
            )
        )
    return out
