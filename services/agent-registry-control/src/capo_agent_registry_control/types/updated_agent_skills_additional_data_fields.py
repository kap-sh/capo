"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedAgentSkillsAdditionalDataFields``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_agent_skills_md_descriptor
    import capo_agent_registry_control.types.updated_agent_skills_package_descriptor
    import capo_agent_registry_control.types.updated_agent_skills_repository_provider
    import capo_agent_registry_control.types.updated_agent_skills_source_configuration


class UpdatedAgentSkillsAdditionalDataFields(TypedDict, closed=True):
    skill_md: NotRequired[
        "capo_agent_registry_control.types.updated_agent_skills_md_descriptor.UpdatedAgentSkillsMdDescriptor"
    ]
    """<p>The patch for the agent skills markdown descriptor field.</p>"""
    skill_package: NotRequired[
        "capo_agent_registry_control.types.updated_agent_skills_package_descriptor.UpdatedAgentSkillsPackageDescriptor"
    ]
    """<p>The patch for the skill package source field.</p>"""
    repository_provider: NotRequired[
        "capo_agent_registry_control.types.updated_agent_skills_repository_provider.UpdatedAgentSkillsRepositoryProvider"
    ]
    """<p>The patch for the repository provider field.</p>"""
    source_configuration: NotRequired[
        "capo_agent_registry_control.types.updated_agent_skills_source_configuration.UpdatedAgentSkillsSourceConfiguration"
    ]
    """<p>The patch for the source configuration field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedAgentSkillsAdditionalDataFields) -> dict:
    out: dict = {}
    if "skill_md" in value:
        import capo_agent_registry_control.types.updated_agent_skills_md_descriptor

        out["skillMd"] = (
            capo_agent_registry_control.types.updated_agent_skills_md_descriptor._serialize_json(
                value["skill_md"]
            )
        )
    if "skill_package" in value:
        import capo_agent_registry_control.types.updated_agent_skills_package_descriptor

        out["skillPackage"] = (
            capo_agent_registry_control.types.updated_agent_skills_package_descriptor._serialize_json(
                value["skill_package"]
            )
        )
    if "repository_provider" in value:
        import capo_agent_registry_control.types.updated_agent_skills_repository_provider

        out["repositoryProvider"] = (
            capo_agent_registry_control.types.updated_agent_skills_repository_provider._serialize_json(
                value["repository_provider"]
            )
        )
    if "source_configuration" in value:
        import capo_agent_registry_control.types.updated_agent_skills_source_configuration

        out["sourceConfiguration"] = (
            capo_agent_registry_control.types.updated_agent_skills_source_configuration._serialize_json(
                value["source_configuration"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedAgentSkillsAdditionalDataFields) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "skill_md" in value:
        import capo_agent_registry_control.types.updated_agent_skills_md_descriptor

        out["skill_md"] = (
            capo_agent_registry_control.types.updated_agent_skills_md_descriptor._redact_sensitive(
                value["skill_md"]
            )
        )
    if "skill_package" in value:
        import capo_agent_registry_control.types.updated_agent_skills_package_descriptor

        out["skill_package"] = (
            capo_agent_registry_control.types.updated_agent_skills_package_descriptor._redact_sensitive(
                value["skill_package"]
            )
        )
    return out
