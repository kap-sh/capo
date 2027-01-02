"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#TaskOutboundMode``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import DeserializationError, SerializationError
from capo_connectcampaignsv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.agentless_config


class TaskOutboundModeAgentlessMember(TypedDict, closed=True):
    agentless: "capo_connectcampaignsv2.types.agentless_config.AgentlessConfig"


TaskOutboundMode: TypeAlias = TaskOutboundModeAgentlessMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: TaskOutboundMode) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TaskOutboundMode: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "agentless" in value:
        import capo_connectcampaignsv2.types.agentless_config

        return {
            "agentless": capo_connectcampaignsv2.types.agentless_config._serialize_json(
                value["agentless"]
            )
        }
    else:
        raise SerializationError("TaskOutboundMode: no variant present")


def _deserialize_json(data: dict) -> TaskOutboundMode:
    if data.get("agentless") is not None:
        import capo_connectcampaignsv2.types.agentless_config

        return {
            "agentless": capo_connectcampaignsv2.types.agentless_config._deserialize_json(
                data["agentless"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TaskOutboundMode: no recognized variant key")
