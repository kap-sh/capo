"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordSynchronizedSource``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_agent_registry_control.errors import DeserializationError, SerializationError
from capo_agent_registry_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_agent_registry_control.types.git_hub_synchronized_source
    import capo_agent_registry_control.types.s3_synchronized_source


class RegistryRecordSynchronizedSourceS3Member(TypedDict, closed=True):
    s3: "capo_agent_registry_control.types.s3_synchronized_source.S3SynchronizedSource"


class RegistryRecordSynchronizedSourceGitHubMember(TypedDict, closed=True):
    gitHub: "capo_agent_registry_control.types.git_hub_synchronized_source.GitHubSynchronizedSource"


RegistryRecordSynchronizedSource: TypeAlias = (
    RegistryRecordSynchronizedSourceS3Member
    | RegistryRecordSynchronizedSourceGitHubMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: RegistryRecordSynchronizedSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RegistryRecordSynchronizedSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        import capo_agent_registry_control.types.s3_synchronized_source

        return {
            "s3": capo_agent_registry_control.types.s3_synchronized_source.serialize_json(
                value["s3"]
            )
        }
    elif "gitHub" in value:
        import capo_agent_registry_control.types.git_hub_synchronized_source

        return {
            "gitHub": capo_agent_registry_control.types.git_hub_synchronized_source.serialize_json(
                value["gitHub"]
            )
        }
    else:
        raise SerializationError("RegistryRecordSynchronizedSource: no variant present")


def deserialize_json(data: dict) -> RegistryRecordSynchronizedSource:
    if data.get("s3") is not None:
        import capo_agent_registry_control.types.s3_synchronized_source

        return {
            "s3": capo_agent_registry_control.types.s3_synchronized_source.deserialize_json(
                data["s3"]
            )
        }
    elif data.get("gitHub") is not None:
        import capo_agent_registry_control.types.git_hub_synchronized_source

        return {
            "gitHub": capo_agent_registry_control.types.git_hub_synchronized_source.deserialize_json(
                data["gitHub"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RegistryRecordSynchronizedSource: no recognized variant key"
        )


def redact_sensitive(value: RegistryRecordSynchronizedSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "s3" in value:
        import capo_agent_registry_control.types.s3_synchronized_source

        out["s3"] = (
            capo_agent_registry_control.types.s3_synchronized_source.redact_sensitive(
                value["s3"]
            )
        )
    if "gitHub" in value:
        import capo_agent_registry_control.types.git_hub_synchronized_source

        out["gitHub"] = (
            capo_agent_registry_control.types.git_hub_synchronized_source.redact_sensitive(
                value["gitHub"]
            )
        )
    return out
