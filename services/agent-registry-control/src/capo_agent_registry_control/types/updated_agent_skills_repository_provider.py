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
def _serialize_json(value: UpdatedAgentSkillsRepositoryProvider) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.agent_skills_repository_provider

        out["optionalValue"] = (
            capo_agent_registry_control.types.agent_skills_repository_provider._serialize_json(
                value["optional_value"]
            )
        )
    return out
