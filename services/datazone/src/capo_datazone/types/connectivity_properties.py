"""Generated from Smithy shape ``com.amazonaws.datazone#ConnectivityProperties``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.authentication_configuration_input
    import capo_datazone.types.compute_environments_list
    import capo_datazone.types.connection_properties
    import capo_datazone.types.physical_connection_requirements
    import capo_datazone.types.property_map


class ConnectivityProperties(TypedDict, closed=True):
    connection_properties: NotRequired[
        "capo_datazone.types.connection_properties.ConnectionProperties"
    ]
    """<p>The connection properties for this configuration.</p>"""
    physical_connection_requirements: NotRequired[
        "capo_datazone.types.physical_connection_requirements.PhysicalConnectionRequirements"
    ]
    """<p>The physical network requirements for the connection, such as the subnet, security group, and VPC settings needed to reach the data source.</p>"""
    name: NotRequired["str"]
    """<p>The name of the connectivity configuration.</p>"""
    description: NotRequired["str"]
    """<p>The description of the connectivity configuration.</p>"""
    validate_credentials: NotRequired["bool"]
    """<p>Specifies whether to validate credentials for the connectivity configuration. Defaults to true if not specified.</p>"""
    validate_for_compute_environments: NotRequired[
        "capo_datazone.types.compute_environments_list.ComputeEnvironmentsList"
    ]
    """<p>The compute environments to use when validating connectivity. The service validates that the connection is reachable from each specified environment.</p>"""
    spark_properties: NotRequired["capo_datazone.types.property_map.PropertyMap"]
    """<p>The Spark properties for this configuration.</p>"""
    athena_properties: NotRequired["capo_datazone.types.property_map.PropertyMap"]
    """<p>The Athena properties for this configuration.</p>"""
    python_properties: NotRequired["capo_datazone.types.property_map.PropertyMap"]
    """<p>The Python properties for this configuration.</p>"""
    authentication_configuration: NotRequired[
        "capo_datazone.types.authentication_configuration_input.AuthenticationConfigurationInput"
    ]
    """<p>The authentication settings for this configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectivityProperties) -> dict:
    out: dict = {}
    if "connection_properties" in value:
        import capo_datazone.types.connection_properties

        out["connectionProperties"] = (
            capo_datazone.types.connection_properties._serialize_json(
                value["connection_properties"]
            )
        )
    if "physical_connection_requirements" in value:
        import capo_datazone.types.physical_connection_requirements

        out["physicalConnectionRequirements"] = (
            capo_datazone.types.physical_connection_requirements._serialize_json(
                value["physical_connection_requirements"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "validate_credentials" in value:
        out["validateCredentials"] = value["validate_credentials"]
    if "validate_for_compute_environments" in value:
        import capo_datazone.types.compute_environments_list

        out["validateForComputeEnvironments"] = (
            capo_datazone.types.compute_environments_list._serialize_json(
                value["validate_for_compute_environments"]
            )
        )
    if "spark_properties" in value:
        import capo_datazone.types.property_map

        out["sparkProperties"] = capo_datazone.types.property_map._serialize_json(
            value["spark_properties"]
        )
    if "athena_properties" in value:
        import capo_datazone.types.property_map

        out["athenaProperties"] = capo_datazone.types.property_map._serialize_json(
            value["athena_properties"]
        )
    if "python_properties" in value:
        import capo_datazone.types.property_map

        out["pythonProperties"] = capo_datazone.types.property_map._serialize_json(
            value["python_properties"]
        )
    if "authentication_configuration" in value:
        import capo_datazone.types.authentication_configuration_input

        out["authenticationConfiguration"] = (
            capo_datazone.types.authentication_configuration_input._serialize_json(
                value["authentication_configuration"]
            )
        )
    return out


def _redact_sensitive(value: ConnectivityProperties) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication_configuration" in value:
        import capo_datazone.types.authentication_configuration_input

        out["authentication_configuration"] = (
            capo_datazone.types.authentication_configuration_input._redact_sensitive(
                value["authentication_configuration"]
            )
        )
    return out
