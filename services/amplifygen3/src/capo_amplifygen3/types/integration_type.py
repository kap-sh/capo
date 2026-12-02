"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationType``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_environment_variable_descriptor_list
    import capo_amplifygen3.types.integration_type_id


class IntegrationType(TypedDict, closed=True):
    id: "capo_amplifygen3.types.integration_type_id.IntegrationTypeId"
    """<p>The ID of the integration.</p>"""
    name: "str"
    """<p>The name of the resource.</p>"""
    environment_variables: "capo_amplifygen3.types.integration_environment_variable_descriptor_list.IntegrationEnvironmentVariableDescriptorList"
    """<p>The environment variables.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationType) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    import capo_amplifygen3.types.integration_environment_variable_descriptor_list

    out["EnvironmentVariables"] = (
        capo_amplifygen3.types.integration_environment_variable_descriptor_list.serialize_json(
            value["environment_variables"]
        )
    )
    return out


def deserialize_json(data: dict) -> IntegrationType:
    out: IntegrationType = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("EnvironmentVariables") is not None:
        import capo_amplifygen3.types.integration_environment_variable_descriptor_list

        out["environment_variables"] = (
            capo_amplifygen3.types.integration_environment_variable_descriptor_list.deserialize_json(
                data["EnvironmentVariables"]
            )
        )
    else:
        out["environment_variables"] = []
    return out
