"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ReasoningContentBlock``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError, SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.reasoning_text_block


class ReasoningContentBlockReasoningTextMember(TypedDict, closed=True):
    reasoningText: "capo_bedrock_runtime.types.reasoning_text_block.ReasoningTextBlock"


class ReasoningContentBlockRedactedContentMember(TypedDict, closed=True):
    redactedContent: "bytes"


ReasoningContentBlock: TypeAlias = (
    ReasoningContentBlockReasoningTextMember
    | ReasoningContentBlockRedactedContentMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ReasoningContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ReasoningContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "reasoningText" in value:
        import capo_bedrock_runtime.types.reasoning_text_block

        return {
            "reasoningText": capo_bedrock_runtime.types.reasoning_text_block._serialize_json(
                value["reasoningText"]
            )
        }
    elif "redactedContent" in value:
        import capo_bedrock_runtime.types._prelude.blob

        return {
            "redactedContent": capo_bedrock_runtime.types._prelude.blob._serialize_json(
                value["redactedContent"]
            )
        }
    else:
        raise SerializationError("ReasoningContentBlock: no variant present")


def _deserialize_json(data: dict) -> ReasoningContentBlock:
    if data.get("reasoningText") is not None:
        import capo_bedrock_runtime.types.reasoning_text_block

        return {
            "reasoningText": capo_bedrock_runtime.types.reasoning_text_block._deserialize_json(
                data["reasoningText"]
            )
        }
    elif data.get("redactedContent") is not None:
        import capo_bedrock_runtime.types._prelude.blob

        return {
            "redactedContent": capo_bedrock_runtime.types._prelude.blob._deserialize_json(
                data["redactedContent"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ReasoningContentBlock: no recognized variant key")
