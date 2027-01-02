"""Generated from Smithy shape ``com.amazonaws.glue#DescribeConnectionTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.auth_configuration
    import capo_glue.types.capabilities
    import capo_glue.types.compute_environment_configuration_map
    import capo_glue.types.description
    import capo_glue.types.name_string
    import capo_glue.types.properties_map
    import capo_glue.types.rest_configuration


class DescribeConnectionTypeResponse(TypedDict, closed=True):
    connection_type: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the connection type.</p>"""
    description: NotRequired["capo_glue.types.description.Description"]
    """<p>A description of the connection type.</p>"""
    capabilities: NotRequired["capo_glue.types.capabilities.Capabilities"]
    """<p>The supported authentication types, data interface types (compute environments), and data operations of the connector.</p>"""
    connection_properties: NotRequired["capo_glue.types.properties_map.PropertiesMap"]
    """<p>Connection properties which are common across compute environments.</p>"""
    connection_options: NotRequired["capo_glue.types.properties_map.PropertiesMap"]
    """<p>Returns properties that can be set when creating a connection in the <code>ConnectionInput.ConnectionProperties</code>. <code>ConnectionOptions</code> defines parameters that can be set in a Spark ETL script in the connection options map passed to a dataframe.</p>"""
    authentication_configuration: NotRequired[
        "capo_glue.types.auth_configuration.AuthConfiguration"
    ]
    """<p>The type of authentication used for the connection.</p>"""
    compute_environment_configurations: NotRequired[
        "capo_glue.types.compute_environment_configuration_map.ComputeEnvironmentConfigurationMap"
    ]
    """<p>The compute environments that are supported by the connection.</p>"""
    physical_connection_requirements: NotRequired[
        "capo_glue.types.properties_map.PropertiesMap"
    ]
    """<p>Physical requirements for a connection, such as VPC, Subnet and Security Group specifications.</p>"""
    athena_connection_properties: NotRequired[
        "capo_glue.types.properties_map.PropertiesMap"
    ]
    """<p>Connection properties specific to the Athena compute environment.</p>"""
    python_connection_properties: NotRequired[
        "capo_glue.types.properties_map.PropertiesMap"
    ]
    """<p>Connection properties specific to the Python compute environment.</p>"""
    spark_connection_properties: NotRequired[
        "capo_glue.types.properties_map.PropertiesMap"
    ]
    """<p>Connection properties specific to the Spark compute environment.</p>"""
    rest_configuration: NotRequired[
        "capo_glue.types.rest_configuration.RestConfiguration"
    ]
    """<p>HTTP request and response configuration, validation endpoint, and entity configurations for REST based data source.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConnectionTypeResponse:
    out: DescribeConnectionTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionType") is not None:
        out["connection_type"] = data["ConnectionType"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Capabilities") is not None:
        import capo_glue.types.capabilities

        out["capabilities"] = capo_glue.types.capabilities._deserialize_aws_json_1_1(
            data["Capabilities"]
        )
    if data.get("ConnectionProperties") is not None:
        import capo_glue.types.properties_map

        out["connection_properties"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["ConnectionProperties"]
            )
        )
    if data.get("ConnectionOptions") is not None:
        import capo_glue.types.properties_map

        out["connection_options"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["ConnectionOptions"]
            )
        )
    if data.get("AuthenticationConfiguration") is not None:
        import capo_glue.types.auth_configuration

        out["authentication_configuration"] = (
            capo_glue.types.auth_configuration._deserialize_aws_json_1_1(
                data["AuthenticationConfiguration"]
            )
        )
    if data.get("ComputeEnvironmentConfigurations") is not None:
        import capo_glue.types.compute_environment_configuration_map

        out["compute_environment_configurations"] = (
            capo_glue.types.compute_environment_configuration_map._deserialize_aws_json_1_1(
                data["ComputeEnvironmentConfigurations"]
            )
        )
    if data.get("PhysicalConnectionRequirements") is not None:
        import capo_glue.types.properties_map

        out["physical_connection_requirements"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["PhysicalConnectionRequirements"]
            )
        )
    if data.get("AthenaConnectionProperties") is not None:
        import capo_glue.types.properties_map

        out["athena_connection_properties"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["AthenaConnectionProperties"]
            )
        )
    if data.get("PythonConnectionProperties") is not None:
        import capo_glue.types.properties_map

        out["python_connection_properties"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["PythonConnectionProperties"]
            )
        )
    if data.get("SparkConnectionProperties") is not None:
        import capo_glue.types.properties_map

        out["spark_connection_properties"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["SparkConnectionProperties"]
            )
        )
    if data.get("RestConfiguration") is not None:
        import capo_glue.types.rest_configuration

        out["rest_configuration"] = (
            capo_glue.types.rest_configuration._deserialize_aws_json_1_1(
                data["RestConfiguration"]
            )
        )
    return out
