"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#RefreshSchemasStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.refresh_schemas_status_type_value
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.t_stamp


class RefreshSchemasStatus(TypedDict, closed=True):
    endpoint_arn: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The Amazon Resource Name (ARN) string that uniquely identifies the endpoint.</p>"""
    replication_instance_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the replication instance.</p>"""
    status: NotRequired[
        "capo_database_migration_service.types.refresh_schemas_status_type_value.RefreshSchemasStatusTypeValue"
    ]
    """<p>The status of the schema.</p>"""
    last_refresh_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date the schema was last refreshed.</p>"""
    last_failure_message: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The last failure message for the schema.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RefreshSchemasStatus:
    out: RefreshSchemasStatus = {}  # type: ignore[typeddict-item]
    if data.get("EndpointArn") is not None:
        out["endpoint_arn"] = data["EndpointArn"]
    if data.get("ReplicationInstanceArn") is not None:
        out["replication_instance_arn"] = data["ReplicationInstanceArn"]
    if data.get("Status") is not None:
        import capo_database_migration_service.types.refresh_schemas_status_type_value

        out["status"] = (
            capo_database_migration_service.types.refresh_schemas_status_type_value._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("LastRefreshDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["last_refresh_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["LastRefreshDate"]
            )
        )
    if data.get("LastFailureMessage") is not None:
        out["last_failure_message"] = data["LastFailureMessage"]
    return out
