"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AgentSkillsPackageDescriptor``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.descriptor_source


class AgentSkillsPackageDescriptor(TypedDict, closed=True):
    source: NotRequired[
        "capo_agent_registry_control.types.descriptor_source.DescriptorSource"
    ]
    """<p>The source of the skill package. Specify an <code>s3://</code> URL of a ZIP object, or a GitHub folder URL together with <code>repositoryProvider</code> set to <code>GITHUB</code>. For a GitHub folder, the registry builds the package from every file in the folder.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSkillsPackageDescriptor) -> dict:
    out: dict = {}
    if "source" in value:
        import capo_agent_registry_control.types.descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.descriptor_source._serialize_json(
                value["source"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AgentSkillsPackageDescriptor:
    out: AgentSkillsPackageDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_agent_registry_control.types.descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.descriptor_source._deserialize_json(
                data["source"]
            )
        )
    return out


def _redact_sensitive(value: AgentSkillsPackageDescriptor) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source" in value:
        import capo_agent_registry_control.types.descriptor_source

        out["source"] = (
            capo_agent_registry_control.types.descriptor_source._redact_sensitive(
                value["source"]
            )
        )
    return out
