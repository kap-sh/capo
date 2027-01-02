"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CollectorHealthCheck``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.collector_status


class CollectorHealthCheck(TypedDict, closed=True):
    collector_status: NotRequired[
        "capo_database_migration_service.types.collector_status.CollectorStatus"
    ]
    """<p>The status of the Fleet Advisor collector.</p>"""
    local_collector_s3_access: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Whether the local collector can access its Amazon S3 bucket.</p>"""
    web_collector_s3_access: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Whether the web collector can access its Amazon S3 bucket.</p>"""
    web_collector_granted_role_based_access: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Whether the role that you provided when creating the Fleet Advisor collector has sufficient permissions to access the Fleet Advisor web collector.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CollectorHealthCheck:
    out: CollectorHealthCheck = {}  # type: ignore[typeddict-item]
    if data.get("CollectorStatus") is not None:
        import capo_database_migration_service.types.collector_status

        out["collector_status"] = (
            capo_database_migration_service.types.collector_status._deserialize_aws_json_1_1(
                data["CollectorStatus"]
            )
        )
    if data.get("LocalCollectorS3Access") is not None:
        out["local_collector_s3_access"] = data["LocalCollectorS3Access"]
    if data.get("WebCollectorS3Access") is not None:
        out["web_collector_s3_access"] = data["WebCollectorS3Access"]
    if data.get("WebCollectorGrantedRoleBasedAccess") is not None:
        out["web_collector_granted_role_based_access"] = data[
            "WebCollectorGrantedRoleBasedAccess"
        ]
    return out
