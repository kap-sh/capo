"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateIntegrationConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_environment_variable_input_list
    import capo_amplifygen3.types.integration_name
    import capo_amplifygen3.types.integration_type_id
    import capo_amplifygen3.types.resource_configuration
    import capo_amplifygen3.types.tag_map


class CreateIntegrationConfigurationRequest(TypedDict, closed=True):
    integration_name: "capo_amplifygen3.types.integration_name.IntegrationName"
    """<p>The name of the integration.</p>"""
    integration_type_id: "capo_amplifygen3.types.integration_type_id.IntegrationTypeId"
    """<p>The ID of the integration type.</p>"""
    resource_configuration: NotRequired[
        "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
    ]
    """<p>The resource configuration for the integration.</p>"""
    tags: NotRequired["capo_amplifygen3.types.tag_map.TagMap"]
    """<p>The tags to apply to the resource.</p>"""
    environment_variables: NotRequired[
        "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
    ]
    """<p>The environment variables.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateIntegrationConfigurationRequest) -> dict:
    out: dict = {}
    out["IntegrationName"] = value["integration_name"]
    out["IntegrationTypeId"] = value["integration_type_id"]
    if "resource_configuration" in value:
        import capo_amplifygen3.types.resource_configuration

        out["ResourceConfiguration"] = (
            capo_amplifygen3.types.resource_configuration.serialize_json(
                value["resource_configuration"]
            )
        )
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map.serialize_json(value["tags"])
    if "environment_variables" in value:
        import capo_amplifygen3.types.integration_environment_variable_input_list

        out["EnvironmentVariables"] = (
            capo_amplifygen3.types.integration_environment_variable_input_list.serialize_json(
                value["environment_variables"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateIntegrationConfigurationRequest:
    out: CreateIntegrationConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationName") is not None:
        out["integration_name"] = data["IntegrationName"]
    else:
        out["integration_name"] = ""
    if data.get("IntegrationTypeId") is not None:
        out["integration_type_id"] = data["IntegrationTypeId"]
    else:
        out["integration_type_id"] = ""
    if data.get("ResourceConfiguration") is not None:
        import capo_amplifygen3.types.resource_configuration

        out["resource_configuration"] = (
            capo_amplifygen3.types.resource_configuration.deserialize_json(
                data["ResourceConfiguration"]
            )
        )
    if data.get("Tags") is not None:
        import capo_amplifygen3.types.tag_map

        out["tags"] = capo_amplifygen3.types.tag_map.deserialize_json(data["Tags"])
    if data.get("EnvironmentVariables") is not None:
        import capo_amplifygen3.types.integration_environment_variable_input_list

        out["environment_variables"] = (
            capo_amplifygen3.types.integration_environment_variable_input_list.deserialize_json(
                data["EnvironmentVariables"]
            )
        )
    return out


def redact_sensitive(value: CreateIntegrationConfigurationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        import capo_amplifygen3.types.integration_environment_variable_input_list

        out["environment_variables"] = (
            capo_amplifygen3.types.integration_environment_variable_input_list.redact_sensitive(
                value["environment_variables"]
            )
        )
    return out
