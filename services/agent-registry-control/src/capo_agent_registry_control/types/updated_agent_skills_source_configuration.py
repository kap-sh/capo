"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedAgentSkillsSourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.agent_skills_source_configuration


class UpdatedAgentSkillsSourceConfiguration(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.agent_skills_source_configuration.AgentSkillsSourceConfiguration"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatedAgentSkillsSourceConfiguration) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.agent_skills_source_configuration

        out["optionalValue"] = (
            capo_agent_registry_control.types.agent_skills_source_configuration.serialize_json(
                value["optional_value"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdatedAgentSkillsSourceConfiguration:
    out: UpdatedAgentSkillsSourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("optionalValue") is not None:
        import capo_agent_registry_control.types.agent_skills_source_configuration

        out["optional_value"] = (
            capo_agent_registry_control.types.agent_skills_source_configuration.deserialize_json(
                data["optionalValue"]
            )
        )
    return out
