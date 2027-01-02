"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessReasoningContentBlockDelta``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.body


class HarnessReasoningContentBlockDeltaTextMember(TypedDict, closed=True):
    text: "str"


class HarnessReasoningContentBlockDeltaRedactedContentMember(TypedDict, closed=True):
    redactedContent: "capo_bedrock_agentcore.types.body.Body"


class HarnessReasoningContentBlockDeltaSignatureMember(TypedDict, closed=True):
    signature: "str"


HarnessReasoningContentBlockDelta: TypeAlias = (
    HarnessReasoningContentBlockDeltaTextMember
    | HarnessReasoningContentBlockDeltaRedactedContentMember
    | HarnessReasoningContentBlockDeltaSignatureMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessReasoningContentBlockDelta:
    if data.get("text") is not None:
        return {"text": data["text"]}
    elif data.get("redactedContent") is not None:
        import capo_bedrock_agentcore.types.body

        return {
            "redactedContent": capo_bedrock_agentcore.types.body._deserialize_json(
                data["redactedContent"]
            )
        }
    elif data.get("signature") is not None:
        return {"signature": data["signature"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "HarnessReasoningContentBlockDelta: no recognized variant key"
        )
