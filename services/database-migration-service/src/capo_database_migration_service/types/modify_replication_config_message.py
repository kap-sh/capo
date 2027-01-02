"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ModifyReplicationConfigMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.compute_config
    import capo_database_migration_service.types.migration_type_value
    import capo_database_migration_service.types.string


class ModifyReplicationConfigMessage(TypedDict, closed=True):
    replication_config_arn: "capo_database_migration_service.types.string.String"
    """<p>The Amazon Resource Name of the replication to modify.</p>"""
    replication_config_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The new replication config to apply to the replication.</p>"""
    replication_type: NotRequired[
        "capo_database_migration_service.types.migration_type_value.MigrationTypeValue"
    ]
    """<p>The type of replication.</p>"""
    table_mappings: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>Table mappings specified in the replication.</p>"""
    replication_settings: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The settings for the replication.</p>"""
    supplemental_settings: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>Additional settings for the replication.</p>"""
    compute_config: NotRequired[
        "capo_database_migration_service.types.compute_config.ComputeConfig"
    ]
    """<p>Configuration parameters for provisioning an DMS Serverless replication.</p>"""
    source_endpoint_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the source endpoint for this DMS serverless replication configuration.</p>"""
    target_endpoint_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyReplicationConfigMessage) -> dict:
    out: dict = {}
    out["ReplicationConfigArn"] = value["replication_config_arn"]
    if "replication_config_identifier" in value:
        out["ReplicationConfigIdentifier"] = value["replication_config_identifier"]
    if "replication_type" in value:
        import capo_database_migration_service.types.migration_type_value

        out["ReplicationType"] = (
            capo_database_migration_service.types.migration_type_value._serialize_aws_json_1_1(
                value["replication_type"]
            )
        )
    if "table_mappings" in value:
        out["TableMappings"] = value["table_mappings"]
    if "replication_settings" in value:
        out["ReplicationSettings"] = value["replication_settings"]
    if "supplemental_settings" in value:
        out["SupplementalSettings"] = value["supplemental_settings"]
    if "compute_config" in value:
        import capo_database_migration_service.types.compute_config

        out["ComputeConfig"] = (
            capo_database_migration_service.types.compute_config._serialize_aws_json_1_1(
                value["compute_config"]
            )
        )
    if "source_endpoint_arn" in value:
        out["SourceEndpointArn"] = value["source_endpoint_arn"]
    if "target_endpoint_arn" in value:
        out["TargetEndpointArn"] = value["target_endpoint_arn"]
    return out
