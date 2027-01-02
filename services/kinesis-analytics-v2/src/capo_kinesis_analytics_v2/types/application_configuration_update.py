"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_code_configuration_update
    import capo_kinesis_analytics_v2.types.application_encryption_configuration_update
    import capo_kinesis_analytics_v2.types.application_snapshot_configuration_update
    import capo_kinesis_analytics_v2.types.application_system_rollback_configuration_update
    import capo_kinesis_analytics_v2.types.environment_property_updates
    import capo_kinesis_analytics_v2.types.flink_application_configuration_update
    import capo_kinesis_analytics_v2.types.sql_application_configuration_update
    import capo_kinesis_analytics_v2.types.vpc_configuration_updates
    import capo_kinesis_analytics_v2.types.zeppelin_application_configuration_update


class ApplicationConfigurationUpdate(TypedDict, closed=True):
    sql_application_configuration_update: NotRequired[
        "capo_kinesis_analytics_v2.types.sql_application_configuration_update.SqlApplicationConfigurationUpdate"
    ]
    """<p>Describes updates to a SQL-based Kinesis Data Analytics application's configuration.</p>"""
    application_code_configuration_update: NotRequired[
        "capo_kinesis_analytics_v2.types.application_code_configuration_update.ApplicationCodeConfigurationUpdate"
    ]
    """<p>Describes updates to an application's code configuration.</p>"""
    flink_application_configuration_update: NotRequired[
        "capo_kinesis_analytics_v2.types.flink_application_configuration_update.FlinkApplicationConfigurationUpdate"
    ]
    """<p>Describes updates to a Managed Service for Apache Flink application's configuration.</p>"""
    environment_property_updates: NotRequired[
        "capo_kinesis_analytics_v2.types.environment_property_updates.EnvironmentPropertyUpdates"
    ]
    """<p>Describes updates to the environment properties for a Managed Service for Apache Flink application.</p>"""
    application_snapshot_configuration_update: NotRequired[
        "capo_kinesis_analytics_v2.types.application_snapshot_configuration_update.ApplicationSnapshotConfigurationUpdate"
    ]
    """<p>Describes whether snapshots are enabled for a Managed Service for Apache Flink application.</p>"""
    application_system_rollback_configuration_update: NotRequired[
        "capo_kinesis_analytics_v2.types.application_system_rollback_configuration_update.ApplicationSystemRollbackConfigurationUpdate"
    ]
    """<p>Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application.</p>"""
    vpc_configuration_updates: NotRequired[
        "capo_kinesis_analytics_v2.types.vpc_configuration_updates.VpcConfigurationUpdates"
    ]
    """<p>Updates to the array of descriptions of VPC configurations available to the application.</p>"""
    zeppelin_application_configuration_update: NotRequired[
        "capo_kinesis_analytics_v2.types.zeppelin_application_configuration_update.ZeppelinApplicationConfigurationUpdate"
    ]
    """<p>Updates to the configuration of a Managed Service for Apache Flink Studio notebook.</p>"""
    application_encryption_configuration_update: NotRequired[
        "capo_kinesis_analytics_v2.types.application_encryption_configuration_update.ApplicationEncryptionConfigurationUpdate"
    ]
    """<p>Represents an update for encryption at rest configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationConfigurationUpdate) -> dict:
    out: dict = {}
    if "sql_application_configuration_update" in value:
        import capo_kinesis_analytics_v2.types.sql_application_configuration_update

        out["SqlApplicationConfigurationUpdate"] = (
            capo_kinesis_analytics_v2.types.sql_application_configuration_update._serialize_aws_json_1_1(
                value["sql_application_configuration_update"]
            )
        )
    if "application_code_configuration_update" in value:
        import capo_kinesis_analytics_v2.types.application_code_configuration_update

        out["ApplicationCodeConfigurationUpdate"] = (
            capo_kinesis_analytics_v2.types.application_code_configuration_update._serialize_aws_json_1_1(
                value["application_code_configuration_update"]
            )
        )
    if "flink_application_configuration_update" in value:
        import capo_kinesis_analytics_v2.types.flink_application_configuration_update

        out["FlinkApplicationConfigurationUpdate"] = (
            capo_kinesis_analytics_v2.types.flink_application_configuration_update._serialize_aws_json_1_1(
                value["flink_application_configuration_update"]
            )
        )
    if "environment_property_updates" in value:
        import capo_kinesis_analytics_v2.types.environment_property_updates

        out["EnvironmentPropertyUpdates"] = (
            capo_kinesis_analytics_v2.types.environment_property_updates._serialize_aws_json_1_1(
                value["environment_property_updates"]
            )
        )
    if "application_snapshot_configuration_update" in value:
        import capo_kinesis_analytics_v2.types.application_snapshot_configuration_update

        out["ApplicationSnapshotConfigurationUpdate"] = (
            capo_kinesis_analytics_v2.types.application_snapshot_configuration_update._serialize_aws_json_1_1(
                value["application_snapshot_configuration_update"]
            )
        )
    if "application_system_rollback_configuration_update" in value:
        import capo_kinesis_analytics_v2.types.application_system_rollback_configuration_update

        out["ApplicationSystemRollbackConfigurationUpdate"] = (
            capo_kinesis_analytics_v2.types.application_system_rollback_configuration_update._serialize_aws_json_1_1(
                value["application_system_rollback_configuration_update"]
            )
        )
    if "vpc_configuration_updates" in value:
        import capo_kinesis_analytics_v2.types.vpc_configuration_updates

        out["VpcConfigurationUpdates"] = (
            capo_kinesis_analytics_v2.types.vpc_configuration_updates._serialize_aws_json_1_1(
                value["vpc_configuration_updates"]
            )
        )
    if "zeppelin_application_configuration_update" in value:
        import capo_kinesis_analytics_v2.types.zeppelin_application_configuration_update

        out["ZeppelinApplicationConfigurationUpdate"] = (
            capo_kinesis_analytics_v2.types.zeppelin_application_configuration_update._serialize_aws_json_1_1(
                value["zeppelin_application_configuration_update"]
            )
        )
    if "application_encryption_configuration_update" in value:
        import capo_kinesis_analytics_v2.types.application_encryption_configuration_update

        out["ApplicationEncryptionConfigurationUpdate"] = (
            capo_kinesis_analytics_v2.types.application_encryption_configuration_update._serialize_aws_json_1_1(
                value["application_encryption_configuration_update"]
            )
        )
    return out
