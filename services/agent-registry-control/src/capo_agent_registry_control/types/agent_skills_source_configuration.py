"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AgentSkillsSourceConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_agent_registry_control.errors import DeserializationError, SerializationError
from capo_agent_registry_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_agent_registry_control.types.s3_source_configuration


class AgentSkillsSourceConfigurationS3Member(TypedDict, closed=True):
    s3: "capo_agent_registry_control.types.s3_source_configuration.S3SourceConfiguration"


AgentSkillsSourceConfiguration: TypeAlias = (
    AgentSkillsSourceConfigurationS3Member | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSkillsSourceConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AgentSkillsSourceConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        import capo_agent_registry_control.types.s3_source_configuration

        return {
            "s3": capo_agent_registry_control.types.s3_source_configuration._serialize_json(
                value["s3"]
            )
        }
    else:
        raise SerializationError("AgentSkillsSourceConfiguration: no variant present")


def _deserialize_json(data: dict) -> AgentSkillsSourceConfiguration:
    if data.get("s3") is not None:
        import capo_agent_registry_control.types.s3_source_configuration

        return {
            "s3": capo_agent_registry_control.types.s3_source_configuration._deserialize_json(
                data["s3"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "AgentSkillsSourceConfiguration: no recognized variant key"
        )
