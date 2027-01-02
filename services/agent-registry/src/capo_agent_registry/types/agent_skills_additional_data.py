"""Generated from Smithy shape ``com.amazonaws.agentregistry#AgentSkillsAdditionalData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry.types.agent_skills_md_descriptor


class AgentSkillsAdditionalData(TypedDict, closed=True):
    skill_md: NotRequired[
        "capo_agent_registry.types.agent_skills_md_descriptor.AgentSkillsMdDescriptor"
    ]
    """<p> The agent skills markdown descriptor associated with the agent skills definition.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentSkillsAdditionalData:
    out: AgentSkillsAdditionalData = {}  # type: ignore[typeddict-item]
    if data.get("skillMd") is not None:
        import capo_agent_registry.types.agent_skills_md_descriptor

        out["skill_md"] = (
            capo_agent_registry.types.agent_skills_md_descriptor._deserialize_json(
                data["skillMd"]
            )
        )
    return out


def _redact_sensitive(value: AgentSkillsAdditionalData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "skill_md" in value:
        import capo_agent_registry.types.agent_skills_md_descriptor

        out["skill_md"] = (
            capo_agent_registry.types.agent_skills_md_descriptor._redact_sensitive(
                value["skill_md"]
            )
        )
    return out
