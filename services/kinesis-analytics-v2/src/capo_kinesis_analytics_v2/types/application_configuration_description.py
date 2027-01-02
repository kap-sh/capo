"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_code_configuration_description
    import capo_kinesis_analytics_v2.types.application_encryption_configuration_description
    import capo_kinesis_analytics_v2.types.application_snapshot_configuration_description
    import capo_kinesis_analytics_v2.types.application_system_rollback_configuration_description
    import capo_kinesis_analytics_v2.types.environment_property_descriptions
    import capo_kinesis_analytics_v2.types.flink_application_configuration_description
    import capo_kinesis_analytics_v2.types.run_configuration_description
    import capo_kinesis_analytics_v2.types.sql_application_configuration_description
    import capo_kinesis_analytics_v2.types.vpc_configuration_descriptions
    import capo_kinesis_analytics_v2.types.zeppelin_application_configuration_description


class ApplicationConfigurationDescription(TypedDict, closed=True):
    sql_application_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.sql_application_configuration_description.SqlApplicationConfigurationDescription"
    ]
    """<p>The details about inputs, outputs, and reference data sources for a SQL-based Kinesis Data Analytics application.</p>"""
    application_code_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.application_code_configuration_description.ApplicationCodeConfigurationDescription"
    ]
    """<p>The details about the application code for a Managed Service for Apache Flink application.</p>"""
    run_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.run_configuration_description.RunConfigurationDescription"
    ]
    """<p>The details about the starting properties for a Managed Service for Apache Flink application.</p>"""
    flink_application_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.flink_application_configuration_description.FlinkApplicationConfigurationDescription"
    ]
    """<p>The details about a Managed Service for Apache Flink application.</p>"""
    environment_property_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.environment_property_descriptions.EnvironmentPropertyDescriptions"
    ]
    """<p>Describes execution properties for a Managed Service for Apache Flink application.</p>"""
    application_snapshot_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.application_snapshot_configuration_description.ApplicationSnapshotConfigurationDescription"
    ]
    """<p>Describes whether snapshots are enabled for a Managed Service for Apache Flink application.</p>"""
    application_system_rollback_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.application_system_rollback_configuration_description.ApplicationSystemRollbackConfigurationDescription"
    ]
    """<p>Describes whether system rollbacks are enabled for a Managed Service for Apache Flink application.</p>"""
    vpc_configuration_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.vpc_configuration_descriptions.VpcConfigurationDescriptions"
    ]
    """<p>The array of descriptions of VPC configurations available to the application.</p>"""
    zeppelin_application_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.zeppelin_application_configuration_description.ZeppelinApplicationConfigurationDescription"
    ]
    """<p>The configuration parameters for a Managed Service for Apache Flink Studio notebook.</p>"""
    application_encryption_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.application_encryption_configuration_description.ApplicationEncryptionConfigurationDescription"
    ]
    """<p>Describes the encryption at rest configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApplicationConfigurationDescription:
    out: ApplicationConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("SqlApplicationConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.sql_application_configuration_description

        out["sql_application_configuration_description"] = (
            capo_kinesis_analytics_v2.types.sql_application_configuration_description._deserialize_aws_json_1_1(
                data["SqlApplicationConfigurationDescription"]
            )
        )
    if data.get("ApplicationCodeConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.application_code_configuration_description

        out["application_code_configuration_description"] = (
            capo_kinesis_analytics_v2.types.application_code_configuration_description._deserialize_aws_json_1_1(
                data["ApplicationCodeConfigurationDescription"]
            )
        )
    if data.get("RunConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.run_configuration_description

        out["run_configuration_description"] = (
            capo_kinesis_analytics_v2.types.run_configuration_description._deserialize_aws_json_1_1(
                data["RunConfigurationDescription"]
            )
        )
    if data.get("FlinkApplicationConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.flink_application_configuration_description

        out["flink_application_configuration_description"] = (
            capo_kinesis_analytics_v2.types.flink_application_configuration_description._deserialize_aws_json_1_1(
                data["FlinkApplicationConfigurationDescription"]
            )
        )
    if data.get("EnvironmentPropertyDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.environment_property_descriptions

        out["environment_property_descriptions"] = (
            capo_kinesis_analytics_v2.types.environment_property_descriptions._deserialize_aws_json_1_1(
                data["EnvironmentPropertyDescriptions"]
            )
        )
    if data.get("ApplicationSnapshotConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.application_snapshot_configuration_description

        out["application_snapshot_configuration_description"] = (
            capo_kinesis_analytics_v2.types.application_snapshot_configuration_description._deserialize_aws_json_1_1(
                data["ApplicationSnapshotConfigurationDescription"]
            )
        )
    if data.get("ApplicationSystemRollbackConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.application_system_rollback_configuration_description

        out["application_system_rollback_configuration_description"] = (
            capo_kinesis_analytics_v2.types.application_system_rollback_configuration_description._deserialize_aws_json_1_1(
                data["ApplicationSystemRollbackConfigurationDescription"]
            )
        )
    if data.get("VpcConfigurationDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.vpc_configuration_descriptions

        out["vpc_configuration_descriptions"] = (
            capo_kinesis_analytics_v2.types.vpc_configuration_descriptions._deserialize_aws_json_1_1(
                data["VpcConfigurationDescriptions"]
            )
        )
    if data.get("ZeppelinApplicationConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.zeppelin_application_configuration_description

        out["zeppelin_application_configuration_description"] = (
            capo_kinesis_analytics_v2.types.zeppelin_application_configuration_description._deserialize_aws_json_1_1(
                data["ZeppelinApplicationConfigurationDescription"]
            )
        )
    if data.get("ApplicationEncryptionConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.application_encryption_configuration_description

        out["application_encryption_configuration_description"] = (
            capo_kinesis_analytics_v2.types.application_encryption_configuration_description._deserialize_aws_json_1_1(
                data["ApplicationEncryptionConfigurationDescription"]
            )
        )
    return out
