"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedAgentSkillsRepositoryProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.agent_skills_repository_provider


class UpdatedAgentSkillsRepositoryProvider(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.agent_skills_repository_provider.AgentSkillsRepositoryProvider"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatedAgentSkillsRepositoryProvider) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.agent_skills_repository_provider

        out["optionalValue"] = (
            capo_agent_registry_control.types.agent_skills_repository_provider.serialize_json(
                value["optional_value"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdatedAgentSkillsRepositoryProvider:
    out: UpdatedAgentSkillsRepositoryProvider = {}  # type: ignore[typeddict-item]
    if data.get("optionalValue") is not None:
        import capo_agent_registry_control.types.agent_skills_repository_provider

        out["optional_value"] = (
            capo_agent_registry_control.types.agent_skills_repository_provider.deserialize_json(
                data["optionalValue"]
            )
        )
    return out
