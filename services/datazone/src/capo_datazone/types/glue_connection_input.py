"""Generated from Smithy shape ``com.amazonaws.datazone#GlueConnectionInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.authentication_configuration_input
    import capo_datazone.types.compute_environments_list
    import capo_datazone.types.connection_properties
    import capo_datazone.types.glue_connection_type
    import capo_datazone.types.physical_connection_requirements
    import capo_datazone.types.property_map


class GlueConnectionInput(TypedDict, closed=True):
    connection_properties: NotRequired[
        "capo_datazone.types.connection_properties.ConnectionProperties"
    ]
    """<p>The connection properties of the Amazon Web Services Glue connection.</p>"""
    physical_connection_requirements: NotRequired[
        "capo_datazone.types.physical_connection_requirements.PhysicalConnectionRequirements"
    ]
    """<p>The physical connection requirements for the Amazon Web Services Glue connection.</p>"""
    name: NotRequired["str"]
    """<p>The name of the Amazon Web Services Glue connection.</p>"""
    description: NotRequired["str"]
    """<p>The description of the Amazon Web Services Glue connection.</p>"""
    connection_type: NotRequired[
        "capo_datazone.types.glue_connection_type.GlueConnectionType"
    ]
    """<p>The connection type of the Amazon Web Services Glue connection.</p>"""
    match_criteria: NotRequired["str"]
    """<p>The match criteria of the Amazon Web Services Glue connection.</p>"""
    validate_credentials: NotRequired["bool"]
    """<p>Speciefies whether to validate credentials of the Amazon Web Services Glue connection.</p>"""
    validate_for_compute_environments: NotRequired[
        "capo_datazone.types.compute_environments_list.ComputeEnvironmentsList"
    ]
    """<p>Speciefies whether to validate for compute environments of the Amazon Web Services Glue connection.</p>"""
    spark_properties: NotRequired["capo_datazone.types.property_map.PropertyMap"]
    """<p>The Spark properties of the Amazon Web Services Glue connection.</p>"""
    athena_properties: NotRequired["capo_datazone.types.property_map.PropertyMap"]
    """<p>The Amazon Athena properties of the Amazon Web Services Glue connection.</p>"""
    python_properties: NotRequired["capo_datazone.types.property_map.PropertyMap"]
    """<p>The Python properties of the Amazon Web Services Glue connection.</p>"""
    authentication_configuration: NotRequired[
        "capo_datazone.types.authentication_configuration_input.AuthenticationConfigurationInput"
    ]
    """<p>The authentication configuration of the Amazon Web Services Glue connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GlueConnectionInput) -> dict:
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
    if "connection_type" in value:
        import capo_datazone.types.glue_connection_type

        out["connectionType"] = (
            capo_datazone.types.glue_connection_type._serialize_json(
                value["connection_type"]
            )
        )
    if "match_criteria" in value:
        out["matchCriteria"] = value["match_criteria"]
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


def _redact_sensitive(value: GlueConnectionInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication_configuration" in value:
        import capo_datazone.types.authentication_configuration_input

        out["authentication_configuration"] = (
            capo_datazone.types.authentication_configuration_input._redact_sensitive(
                value["authentication_configuration"]
            )
        )
    return out
