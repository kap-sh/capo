"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ZeppelinApplicationConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_kinesis_analytics_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.catalog_configuration_description
    import capo_kinesis_analytics_v2.types.custom_artifacts_configuration_description_list
    import capo_kinesis_analytics_v2.types.deploy_as_application_configuration_description
    import capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration_description


class ZeppelinApplicationConfigurationDescription(TypedDict, closed=True):
    monitoring_configuration_description: "capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration_description.ZeppelinMonitoringConfigurationDescription"
    """<p>The monitoring configuration of a Managed Service for Apache Flink Studio notebook.</p>"""
    catalog_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.catalog_configuration_description.CatalogConfigurationDescription"
    ]
    """<p>The Amazon Glue Data Catalog that is associated with the Managed Service for Apache Flink Studio notebook.</p>"""
    deploy_as_application_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.deploy_as_application_configuration_description.DeployAsApplicationConfigurationDescription"
    ]
    """<p>The parameters required to deploy a Managed Service for Apache Flink Studio notebook as an application with durable state.</p>"""
    custom_artifacts_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.custom_artifacts_configuration_description_list.CustomArtifactsConfigurationDescriptionList"
    ]
    """<p>Custom artifacts are dependency JARs and user-defined functions (UDF).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ZeppelinApplicationConfigurationDescription:
    out: ZeppelinApplicationConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration_description

        out["monitoring_configuration_description"] = (
            capo_kinesis_analytics_v2.types.zeppelin_monitoring_configuration_description._deserialize_aws_json_1_1(
                data["MonitoringConfigurationDescription"]
            )
        )
    else:
        raise DeserializationError(
            "ZeppelinApplicationConfigurationDescription.monitoring_configuration_description required"
        )
    if data.get("CatalogConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.catalog_configuration_description

        out["catalog_configuration_description"] = (
            capo_kinesis_analytics_v2.types.catalog_configuration_description._deserialize_aws_json_1_1(
                data["CatalogConfigurationDescription"]
            )
        )
    if data.get("DeployAsApplicationConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.deploy_as_application_configuration_description

        out["deploy_as_application_configuration_description"] = (
            capo_kinesis_analytics_v2.types.deploy_as_application_configuration_description._deserialize_aws_json_1_1(
                data["DeployAsApplicationConfigurationDescription"]
            )
        )
    if data.get("CustomArtifactsConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.custom_artifacts_configuration_description_list

        out["custom_artifacts_configuration_description"] = (
            capo_kinesis_analytics_v2.types.custom_artifacts_configuration_description_list._deserialize_aws_json_1_1(
                data["CustomArtifactsConfigurationDescription"]
            )
        )
    return out
