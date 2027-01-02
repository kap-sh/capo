"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ZeppelinApplicationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.catalog_configuration
    import capo_kinesis_analytics_v2.types.custom_artifacts_configuration_list
    import capo_kinesis_analytics_v2.types.deploy_as_application_configuration
    import capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration


class ZeppelinApplicationConfiguration(TypedDict, closed=True):
    monitoring_configuration: NotRequired[
        "capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration.ZeppelinMonitoringConfiguration"
    ]
    """<p>The monitoring configuration of a Managed Service for Apache Flink Studio notebook.</p>"""
    catalog_configuration: NotRequired[
        "capo_kinesis_analytics_v2.types.catalog_configuration.CatalogConfiguration"
    ]
    """<p>The Amazon Glue Data Catalog that you use in queries in a Managed Service for Apache Flink Studio notebook.</p>"""
    deploy_as_application_configuration: NotRequired[
        "capo_kinesis_analytics_v2.types.deploy_as_application_configuration.DeployAsApplicationConfiguration"
    ]
    """<p>The information required to deploy a Managed Service for Apache Flink Studio notebook as an application with durable state.</p>"""
    custom_artifacts_configuration: NotRequired[
        "capo_kinesis_analytics_v2.types.custom_artifacts_configuration_list.CustomArtifactsConfigurationList"
    ]
    """<p>Custom artifacts are dependency JARs and user-defined functions (UDF).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ZeppelinApplicationConfiguration) -> dict:
    out: dict = {}
    if "monitoring_configuration" in value:
        import capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration

        out["MonitoringConfiguration"] = (
            capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration._serialize_aws_json_1_1(
                value["monitoring_configuration"]
            )
        )
    if "catalog_configuration" in value:
        import capo_kinesis_analytics_v2.types.catalog_configuration

        out["CatalogConfiguration"] = (
            capo_kinesis_analytics_v2.types.catalog_configuration._serialize_aws_json_1_1(
                value["catalog_configuration"]
            )
        )
    if "deploy_as_application_configuration" in value:
        import capo_kinesis_analytics_v2.types.deploy_as_application_configuration

        out["DeployAsApplicationConfiguration"] = (
            capo_kinesis_analytics_v2.types.deploy_as_application_configuration._serialize_aws_json_1_1(
                value["deploy_as_application_configuration"]
            )
        )
    if "custom_artifacts_configuration" in value:
        import capo_kinesis_analytics_v2.types.custom_artifacts_configuration_list

        out["CustomArtifactsConfiguration"] = (
            capo_kinesis_analytics_v2.types.custom_artifacts_configuration_list._serialize_aws_json_1_1(
                value["custom_artifacts_configuration"]
            )
        )
    return out
