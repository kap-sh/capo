"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetIntegrationConfigurationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.integration_arn
    import capo_amplifygen3.types.integration_environment_variable_list
    import capo_amplifygen3.types.integration_name
    import capo_amplifygen3.types.integration_type_id
    import capo_amplifygen3.types.resource_configuration


class GetIntegrationConfigurationResponse(TypedDict, closed=True):
    integration_name: "capo_amplifygen3.types.integration_name.IntegrationName"
    """<p>The name of the integration.</p>"""
    integration_arn: "capo_amplifygen3.types.integration_arn.IntegrationArn"
    """<p>The Amazon Resource Name (ARN) of the integration.</p>"""
    integration_type_id: "capo_amplifygen3.types.integration_type_id.IntegrationTypeId"
    """<p>The ID of the integration type.</p>"""
    resource_configuration: NotRequired[
        "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
    ]
    """<p>The resource configuration for the integration.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the integration configuration was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the integration configuration was last updated. The value is in ISO-8601 format.</p>"""
    environment_variables: "capo_amplifygen3.types.integration_environment_variable_list.IntegrationEnvironmentVariableList"
    """<p>The environment variables.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIntegrationConfigurationResponse) -> dict:
    out: dict = {}
    out["IntegrationName"] = value["integration_name"]
    out["IntegrationArn"] = value["integration_arn"]
    out["IntegrationTypeId"] = value["integration_type_id"]
    if "resource_configuration" in value:
        import capo_amplifygen3.types.resource_configuration

        out["ResourceConfiguration"] = (
            capo_amplifygen3.types.resource_configuration.serialize_json(
                value["resource_configuration"]
            )
        )
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    import capo_amplifygen3.types.integration_environment_variable_list

    out["EnvironmentVariables"] = (
        capo_amplifygen3.types.integration_environment_variable_list.serialize_json(
            value["environment_variables"]
        )
    )
    return out


def deserialize_json(data: dict) -> GetIntegrationConfigurationResponse:
    out: GetIntegrationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationName") is not None:
        out["integration_name"] = data["IntegrationName"]
    else:
        out["integration_name"] = ""
    if data.get("IntegrationArn") is not None:
        out["integration_arn"] = data["IntegrationArn"]
    else:
        out["integration_arn"] = ""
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
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("EnvironmentVariables") is not None:
        import capo_amplifygen3.types.integration_environment_variable_list

        out["environment_variables"] = (
            capo_amplifygen3.types.integration_environment_variable_list.deserialize_json(
                data["EnvironmentVariables"]
            )
        )
    else:
        out["environment_variables"] = []
    return out


def redact_sensitive(value: GetIntegrationConfigurationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        import capo_amplifygen3.types.integration_environment_variable_list

        out["environment_variables"] = (
            capo_amplifygen3.types.integration_environment_variable_list.redact_sensitive(
                value["environment_variables"]
            )
        )
    return out
