"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageContentBlockDelta``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError
from capo_devops_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_devops_agent.types.send_message_json_delta
    import capo_devops_agent.types.send_message_text_delta


class SendMessageContentBlockDeltaTextDeltaMember(TypedDict, closed=True):
    textDelta: "capo_devops_agent.types.send_message_text_delta.SendMessageTextDelta"


class SendMessageContentBlockDeltaJsonDeltaMember(TypedDict, closed=True):
    jsonDelta: "capo_devops_agent.types.send_message_json_delta.SendMessageJsonDelta"


SendMessageContentBlockDelta: TypeAlias = (
    SendMessageContentBlockDeltaTextDeltaMember
    | SendMessageContentBlockDeltaJsonDeltaMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageContentBlockDelta:
    if data.get("textDelta") is not None:
        import capo_devops_agent.types.send_message_text_delta

        return {
            "textDelta": capo_devops_agent.types.send_message_text_delta._deserialize_json(
                data["textDelta"]
            )
        }
    elif data.get("jsonDelta") is not None:
        import capo_devops_agent.types.send_message_json_delta

        return {
            "jsonDelta": capo_devops_agent.types.send_message_json_delta._deserialize_json(
                data["jsonDelta"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "SendMessageContentBlockDelta: no recognized variant key"
        )
