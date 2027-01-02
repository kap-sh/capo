"""Generated from Smithy shape ``com.amazonaws.glue#Blueprint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint_parameter_spec
    import capo_glue.types.blueprint_status
    import capo_glue.types.error_string
    import capo_glue.types.generic512_char_string
    import capo_glue.types.generic_string
    import capo_glue.types.last_active_definition
    import capo_glue.types.orchestration_name_string
    import capo_glue.types.timestamp_value


class Blueprint(TypedDict, closed=True):
    name: NotRequired[
        "capo_glue.types.orchestration_name_string.OrchestrationNameString"
    ]
    """<p>The name of the blueprint.</p>"""
    description: NotRequired[
        "capo_glue.types.generic512_char_string.Generic512CharString"
    ]
    """<p>The description of the blueprint.</p>"""
    created_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time the blueprint was registered.</p>"""
    last_modified_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time the blueprint was last modified.</p>"""
    parameter_spec: NotRequired[
        "capo_glue.types.blueprint_parameter_spec.BlueprintParameterSpec"
    ]
    """<p>A JSON string that indicates the list of parameter specifications for the blueprint.</p>"""
    blueprint_location: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>Specifies the path in Amazon S3 where the blueprint is published.</p>"""
    blueprint_service_location: NotRequired[
        "capo_glue.types.generic_string.GenericString"
    ]
    """<p>Specifies a path in Amazon S3 where the blueprint is copied when you call <code>CreateBlueprint/UpdateBlueprint</code> to register the blueprint in Glue.</p>"""
    status: NotRequired["capo_glue.types.blueprint_status.BlueprintStatus"]
    """<p>The status of the blueprint registration.</p> <ul> <li> <p>Creating — The blueprint registration is in progress.</p> </li> <li> <p>Active — The blueprint has been successfully registered.</p> </li> <li> <p>Updating — An update to the blueprint registration is in progress.</p> </li> <li> <p>Failed — The blueprint registration failed.</p> </li> </ul>"""
    error_message: NotRequired["capo_glue.types.error_string.ErrorString"]
    """<p>An error message.</p>"""
    last_active_definition: NotRequired[
        "capo_glue.types.last_active_definition.LastActiveDefinition"
    ]
    """<p>When there are multiple versions of a blueprint and the latest version has some errors, this attribute indicates the last successful blueprint definition that is available with the service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Blueprint:
    out: Blueprint = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedOn") is not None:
        import capo_glue.types.timestamp_value

        out["created_on"] = capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
            data["CreatedOn"]
        )
    if data.get("LastModifiedOn") is not None:
        import capo_glue.types.timestamp_value

        out["last_modified_on"] = (
            capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
                data["LastModifiedOn"]
            )
        )
    if data.get("ParameterSpec") is not None:
        out["parameter_spec"] = data["ParameterSpec"]
    if data.get("BlueprintLocation") is not None:
        out["blueprint_location"] = data["BlueprintLocation"]
    if data.get("BlueprintServiceLocation") is not None:
        out["blueprint_service_location"] = data["BlueprintServiceLocation"]
    if data.get("Status") is not None:
        import capo_glue.types.blueprint_status

        out["status"] = capo_glue.types.blueprint_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("LastActiveDefinition") is not None:
        import capo_glue.types.last_active_definition

        out["last_active_definition"] = (
            capo_glue.types.last_active_definition._deserialize_aws_json_1_1(
                data["LastActiveDefinition"]
            )
        )
    return out
