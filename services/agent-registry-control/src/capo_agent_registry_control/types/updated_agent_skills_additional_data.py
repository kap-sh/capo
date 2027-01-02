"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedAgentSkillsAdditionalData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_agent_skills_additional_data_fields


class UpdatedAgentSkillsAdditionalData(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.updated_agent_skills_additional_data_fields.UpdatedAgentSkillsAdditionalDataFields"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedAgentSkillsAdditionalData) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_agent_skills_additional_data_fields

        out["optionalValue"] = (
            capo_agent_registry_control.types.updated_agent_skills_additional_data_fields._serialize_json(
                value["optional_value"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedAgentSkillsAdditionalData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "optional_value" in value:
        import capo_agent_registry_control.types.updated_agent_skills_additional_data_fields

        out["optional_value"] = (
            capo_agent_registry_control.types.updated_agent_skills_additional_data_fields._redact_sensitive(
                value["optional_value"]
            )
        )
    return out
