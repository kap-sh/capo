"""Generated from Smithy shape ``com.amazonaws.amplifygen3#UpdateIntegrationConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_environment_variable_input_list
    import capo_amplifygen3.types.integration_environment_variable_key_list
    import capo_amplifygen3.types.integration_name
    import capo_amplifygen3.types.integration_type_id
    import capo_amplifygen3.types.resource_configuration


class UpdateIntegrationConfigurationRequest(TypedDict, closed=True):
    integration_name: "capo_amplifygen3.types.integration_name.IntegrationName"
    """<p>The name of the integration.</p>"""
    integration_type_id: NotRequired[
        "capo_amplifygen3.types.integration_type_id.IntegrationTypeId"
    ]
    """<p>The ID of the integration type.</p>"""
    resource_configuration: NotRequired[
        "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
    ]
    """<p>The resource configuration for the integration.</p>"""
    environment_variables: NotRequired[
        "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
    ]
    """<p>The environment variables.</p>"""
    remove_environment_variable_keys: NotRequired[
        "capo_amplifygen3.types.integration_environment_variable_key_list.IntegrationEnvironmentVariableKeyList"
    ]
    """<p>The keys of the environment variables to remove.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateIntegrationConfigurationRequest) -> dict:
    out: dict = {}
    if "integration_type_id" in value:
        out["IntegrationTypeId"] = value["integration_type_id"]
    if "resource_configuration" in value:
        import capo_amplifygen3.types.resource_configuration

        out["ResourceConfiguration"] = (
            capo_amplifygen3.types.resource_configuration.serialize_json(
                value["resource_configuration"]
            )
        )
    if "environment_variables" in value:
        import capo_amplifygen3.types.integration_environment_variable_input_list

        out["EnvironmentVariables"] = (
            capo_amplifygen3.types.integration_environment_variable_input_list.serialize_json(
                value["environment_variables"]
            )
        )
    if "remove_environment_variable_keys" in value:
        import capo_amplifygen3.types.integration_environment_variable_key_list

        out["RemoveEnvironmentVariableKeys"] = (
            capo_amplifygen3.types.integration_environment_variable_key_list.serialize_json(
                value["remove_environment_variable_keys"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateIntegrationConfigurationRequest:
    out: UpdateIntegrationConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationName") is not None:
        out["integration_name"] = data["IntegrationName"]
    else:
        out["integration_name"] = ""
    if data.get("IntegrationTypeId") is not None:
        out["integration_type_id"] = data["IntegrationTypeId"]
    if data.get("ResourceConfiguration") is not None:
        import capo_amplifygen3.types.resource_configuration

        out["resource_configuration"] = (
            capo_amplifygen3.types.resource_configuration.deserialize_json(
                data["ResourceConfiguration"]
            )
        )
    if data.get("EnvironmentVariables") is not None:
        import capo_amplifygen3.types.integration_environment_variable_input_list

        out["environment_variables"] = (
            capo_amplifygen3.types.integration_environment_variable_input_list.deserialize_json(
                data["EnvironmentVariables"]
            )
        )
    if data.get("RemoveEnvironmentVariableKeys") is not None:
        import capo_amplifygen3.types.integration_environment_variable_key_list

        out["remove_environment_variable_keys"] = (
            capo_amplifygen3.types.integration_environment_variable_key_list.deserialize_json(
                data["RemoveEnvironmentVariableKeys"]
            )
        )
    return out


def redact_sensitive(value: UpdateIntegrationConfigurationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        import capo_amplifygen3.types.integration_environment_variable_input_list

        out["environment_variables"] = (
            capo_amplifygen3.types.integration_environment_variable_input_list.redact_sensitive(
                value["environment_variables"]
            )
        )
    return out
