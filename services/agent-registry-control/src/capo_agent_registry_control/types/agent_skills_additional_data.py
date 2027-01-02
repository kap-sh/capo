"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AgentSkillsAdditionalData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.agent_skills_md_descriptor
    import capo_agent_registry_control.types.agent_skills_package_descriptor
    import capo_agent_registry_control.types.agent_skills_repository_provider
    import capo_agent_registry_control.types.agent_skills_source_configuration


class AgentSkillsAdditionalData(TypedDict, closed=True):
    skill_md: NotRequired[
        "capo_agent_registry_control.types.agent_skills_md_descriptor.AgentSkillsMdDescriptor"
    ]
    """<p>The markdown skill content associated with an agent skills definition.</p>"""
    skill_package: NotRequired[
        "capo_agent_registry_control.types.agent_skills_package_descriptor.AgentSkillsPackageDescriptor"
    ]
    """<p>The source that the registry synchronizes the full skill package from. The registry validates and stores the package, sets <code>skillMd.data</code> from its SKILL.md, and returns the package in the <code>artifact</code> member of <code>GetRegistryRecord</code>. You can't set both this source and <code>skillMd.source</code>.</p>"""
    repository_provider: NotRequired[
        "capo_agent_registry_control.types.agent_skills_repository_provider.AgentSkillsRepositoryProvider"
    ]
    """<p>The repository provider of the record's skill source. Set it to <code>GITHUB</code> when <code>skillMd.source</code> or <code>skillPackage.source</code> is a GitHub folder URL. The registry treats an <code>https://</code> source as a GitHub source only when this member is set. Don't set it for an Amazon S3 source.</p>"""
    source_configuration: NotRequired[
        "capo_agent_registry_control.types.agent_skills_source_configuration.AgentSkillsSourceConfiguration"
    ]
    """<p>The provider-specific settings of the record's skill source. For an Amazon S3 source, <code>s3.bucketOwnerAccountId</code> specifies the account that owns the source bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSkillsAdditionalData) -> dict:
    out: dict = {}
    if "skill_md" in value:
        import capo_agent_registry_control.types.agent_skills_md_descriptor

        out["skillMd"] = (
            capo_agent_registry_control.types.agent_skills_md_descriptor._serialize_json(
                value["skill_md"]
            )
        )
    if "skill_package" in value:
        import capo_agent_registry_control.types.agent_skills_package_descriptor

        out["skillPackage"] = (
            capo_agent_registry_control.types.agent_skills_package_descriptor._serialize_json(
                value["skill_package"]
            )
        )
    if "repository_provider" in value:
        import capo_agent_registry_control.types.agent_skills_repository_provider

        out["repositoryProvider"] = (
            capo_agent_registry_control.types.agent_skills_repository_provider._serialize_json(
                value["repository_provider"]
            )
        )
    if "source_configuration" in value:
        import capo_agent_registry_control.types.agent_skills_source_configuration

        out["sourceConfiguration"] = (
            capo_agent_registry_control.types.agent_skills_source_configuration._serialize_json(
                value["source_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AgentSkillsAdditionalData:
    out: AgentSkillsAdditionalData = {}  # type: ignore[typeddict-item]
    if data.get("skillMd") is not None:
        import capo_agent_registry_control.types.agent_skills_md_descriptor

        out["skill_md"] = (
            capo_agent_registry_control.types.agent_skills_md_descriptor._deserialize_json(
                data["skillMd"]
            )
        )
    if data.get("skillPackage") is not None:
        import capo_agent_registry_control.types.agent_skills_package_descriptor

        out["skill_package"] = (
            capo_agent_registry_control.types.agent_skills_package_descriptor._deserialize_json(
                data["skillPackage"]
            )
        )
    if data.get("repositoryProvider") is not None:
        import capo_agent_registry_control.types.agent_skills_repository_provider

        out["repository_provider"] = (
            capo_agent_registry_control.types.agent_skills_repository_provider._deserialize_json(
                data["repositoryProvider"]
            )
        )
    if data.get("sourceConfiguration") is not None:
        import capo_agent_registry_control.types.agent_skills_source_configuration

        out["source_configuration"] = (
            capo_agent_registry_control.types.agent_skills_source_configuration._deserialize_json(
                data["sourceConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: AgentSkillsAdditionalData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "skill_md" in value:
        import capo_agent_registry_control.types.agent_skills_md_descriptor

        out["skill_md"] = (
            capo_agent_registry_control.types.agent_skills_md_descriptor._redact_sensitive(
                value["skill_md"]
            )
        )
    if "skill_package" in value:
        import capo_agent_registry_control.types.agent_skills_package_descriptor

        out["skill_package"] = (
            capo_agent_registry_control.types.agent_skills_package_descriptor._redact_sensitive(
                value["skill_package"]
            )
        )
    return out
