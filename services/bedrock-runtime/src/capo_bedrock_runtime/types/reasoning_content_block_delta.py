"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ReasoningContentBlockDelta``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember


class ReasoningContentBlockDeltaTextMember(TypedDict, closed=True):
    text: "str"


class ReasoningContentBlockDeltaRedactedContentMember(TypedDict, closed=True):
    redactedContent: "bytes"


class ReasoningContentBlockDeltaSignatureMember(TypedDict, closed=True):
    signature: "str"


ReasoningContentBlockDelta: TypeAlias = (
    ReasoningContentBlockDeltaTextMember
    | ReasoningContentBlockDeltaRedactedContentMember
    | ReasoningContentBlockDeltaSignatureMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReasoningContentBlockDelta:
    if data.get("text") is not None:
        return {"text": data["text"]}
    elif data.get("redactedContent") is not None:
        import capo_bedrock_runtime.types._prelude.blob

        return {
            "redactedContent": capo_bedrock_runtime.types._prelude.blob._deserialize_json(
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
            "ReasoningContentBlockDelta: no recognized variant key"
        )
