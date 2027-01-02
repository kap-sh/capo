"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedAgentSkillsDefinitionDescriptorFields``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_agent_skills_additional_data
    import capo_agent_registry_control.types.updated_data_schema_version
    import capo_agent_registry_control.types.updated_descriptor_data


class UpdatedAgentSkillsDefinitionDescriptorFields(TypedDict, closed=True):
    data: NotRequired[
        "capo_agent_registry_control.types.updated_descriptor_data.UpdatedDescriptorData"
    ]
    """<p>The patch for the descriptor's data field.</p>"""
    data_schema_version: NotRequired[
        "capo_agent_registry_control.types.updated_data_schema_version.UpdatedDataSchemaVersion"
    ]
    """<p>The patch for the descriptor's data schema version field.</p>"""
    additional_data: NotRequired[
        "capo_agent_registry_control.types.updated_agent_skills_additional_data.UpdatedAgentSkillsAdditionalData"
    ]
    """<p>The patch for the descriptor's additional data field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedAgentSkillsDefinitionDescriptorFields) -> dict:
    out: dict = {}
    if "data" in value:
        import capo_agent_registry_control.types.updated_descriptor_data

        out["data"] = (
            capo_agent_registry_control.types.updated_descriptor_data._serialize_json(
                value["data"]
            )
        )
    if "data_schema_version" in value:
        import capo_agent_registry_control.types.updated_data_schema_version

        out["dataSchemaVersion"] = (
            capo_agent_registry_control.types.updated_data_schema_version._serialize_json(
                value["data_schema_version"]
            )
        )
    if "additional_data" in value:
        import capo_agent_registry_control.types.updated_agent_skills_additional_data

        out["additionalData"] = (
            capo_agent_registry_control.types.updated_agent_skills_additional_data._serialize_json(
                value["additional_data"]
            )
        )
    return out


def _redact_sensitive(
    value: UpdatedAgentSkillsDefinitionDescriptorFields,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        import capo_agent_registry_control.types.updated_descriptor_data

        out["data"] = (
            capo_agent_registry_control.types.updated_descriptor_data._redact_sensitive(
                value["data"]
            )
        )
    if "additional_data" in value:
        import capo_agent_registry_control.types.updated_agent_skills_additional_data

        out["additional_data"] = (
            capo_agent_registry_control.types.updated_agent_skills_additional_data._redact_sensitive(
                value["additional_data"]
            )
        )
    return out
