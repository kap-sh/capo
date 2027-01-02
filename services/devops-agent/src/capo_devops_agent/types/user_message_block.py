"""Generated from Smithy shape ``com.amazonaws.devopsagent#UserMessageBlock``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError
from capo_devops_agent.types._unknown import UnknownUnionMember


class UserMessageBlockTextMember(TypedDict, closed=True):
    text: "str"


class UserMessageBlockToolResultMember(TypedDict, closed=True):
    toolResult: "object"


UserMessageBlock: TypeAlias = (
    UserMessageBlockTextMember | UserMessageBlockToolResultMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserMessageBlock:
    if data.get("text") is not None:
        return {"text": data["text"]}
    elif data.get("toolResult") is not None:
        return {"toolResult": data["toolResult"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("UserMessageBlock: no recognized variant key")
