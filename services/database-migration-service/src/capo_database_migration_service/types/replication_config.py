"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.compute_config
    import capo_database_migration_service.types.migration_type_value
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.t_stamp


class ReplicationConfig(TypedDict, closed=True):
    replication_config_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The identifier for the <code>ReplicationConfig</code> associated with the replication.</p>"""
    replication_config_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of this DMS Serverless replication configuration.</p>"""
    source_endpoint_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the source endpoint for this DMS serverless replication configuration.</p>"""
    target_endpoint_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration.</p>"""
    replication_type: NotRequired[
        "capo_database_migration_service.types.migration_type_value.MigrationTypeValue"
    ]
    """<p>The type of the replication.</p>"""
    compute_config: NotRequired[
        "capo_database_migration_service.types.compute_config.ComputeConfig"
    ]
    """<p>Configuration parameters for provisioning an DMS serverless replication.</p>"""
    replication_settings: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>Configuration parameters for an DMS serverless replication.</p>"""
    supplemental_settings: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>Additional parameters for an DMS serverless replication.</p>"""
    table_mappings: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>Table mappings specified in the replication.</p>"""
    replication_config_create_time: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The time the serverless replication config was created.</p>"""
    replication_config_update_time: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The time the serverless replication config was updated.</p>"""
    is_read_only: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates whether the replication configuration is read-only. When set to <code>true</code>, this replication configuration is managed by DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete read-only replication configurations through their associated zero-ETL integration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReplicationConfig:
    out: ReplicationConfig = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationConfigIdentifier") is not None:
        out["replication_config_identifier"] = data["ReplicationConfigIdentifier"]
    if data.get("ReplicationConfigArn") is not None:
        out["replication_config_arn"] = data["ReplicationConfigArn"]
    if data.get("SourceEndpointArn") is not None:
        out["source_endpoint_arn"] = data["SourceEndpointArn"]
    if data.get("TargetEndpointArn") is not None:
        out["target_endpoint_arn"] = data["TargetEndpointArn"]
    if data.get("ReplicationType") is not None:
        import capo_database_migration_service.types.migration_type_value

        out["replication_type"] = (
            capo_database_migration_service.types.migration_type_value._deserialize_aws_json_1_1(
                data["ReplicationType"]
            )
        )
    if data.get("ComputeConfig") is not None:
        import capo_database_migration_service.types.compute_config

        out["compute_config"] = (
            capo_database_migration_service.types.compute_config._deserialize_aws_json_1_1(
                data["ComputeConfig"]
            )
        )
    if data.get("ReplicationSettings") is not None:
        out["replication_settings"] = data["ReplicationSettings"]
    if data.get("SupplementalSettings") is not None:
        out["supplemental_settings"] = data["SupplementalSettings"]
    if data.get("TableMappings") is not None:
        out["table_mappings"] = data["TableMappings"]
    if data.get("ReplicationConfigCreateTime") is not None:
        import capo_database_migration_service.types.t_stamp

        out["replication_config_create_time"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["ReplicationConfigCreateTime"]
            )
        )
    if data.get("ReplicationConfigUpdateTime") is not None:
        import capo_database_migration_service.types.t_stamp

        out["replication_config_update_time"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["ReplicationConfigUpdateTime"]
            )
        )
    if data.get("IsReadOnly") is not None:
        out["is_read_only"] = data["IsReadOnly"]
    return out
