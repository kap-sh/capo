"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedAgentSkillsPackageDescriptor``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.agent_skills_package_descriptor


class UpdatedAgentSkillsPackageDescriptor(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.agent_skills_package_descriptor.AgentSkillsPackageDescriptor"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedAgentSkillsPackageDescriptor) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.agent_skills_package_descriptor

        out["optionalValue"] = (
            capo_agent_registry_control.types.agent_skills_package_descriptor._serialize_json(
                value["optional_value"]
            )
        )
    return out


def _redact_sensitive(value: UpdatedAgentSkillsPackageDescriptor) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "optional_value" in value:
        import capo_agent_registry_control.types.agent_skills_package_descriptor

        out["optional_value"] = (
            capo_agent_registry_control.types.agent_skills_package_descriptor._redact_sensitive(
                value["optional_value"]
            )
        )
    return out
