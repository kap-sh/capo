"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedAgentSkillsDefinitionDescriptor``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_agent_skills_definition_descriptor_fields


class UpdatedAgentSkillsDefinitionDescriptor(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.updated_agent_skills_definition_descriptor_fields.UpdatedAgentSkillsDefinitionDescriptorFields"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedAgentSkillsDefinitionDescriptor) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_agent_skills_definition_descriptor_fields

        out["optionalValue"] = (
            capo_agent_registry_control.types.updated_agent_skills_definition_descriptor_fields._serialize_json(
                value["optional_value"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedAgentSkillsDefinitionDescriptor) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_agent_skills_definition_descriptor_fields

        out["optional_value"] = (
            capo_agent_registry_control.types.updated_agent_skills_definition_descriptor_fields._redact_sensitive(
                value["optional_value"]
            )
        )
    return out
