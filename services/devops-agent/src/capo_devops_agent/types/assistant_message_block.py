"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssistantMessageBlock``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError
from capo_devops_agent.types._unknown import UnknownUnionMember


class AssistantMessageBlockTextMember(TypedDict, closed=True):
    text: "str"


class AssistantMessageBlockToolUseMember(TypedDict, closed=True):
    toolUse: "object"


AssistantMessageBlock: TypeAlias = (
    AssistantMessageBlockTextMember
    | AssistantMessageBlockToolUseMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssistantMessageBlock:
    if data.get("text") is not None:
        return {"text": data["text"]}
    elif data.get("toolUse") is not None:
        return {"toolUse": data["toolUse"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AssistantMessageBlock: no recognized variant key")
