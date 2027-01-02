"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessReasoningContentBlock``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_reasoning_text_block


class HarnessReasoningContentBlockReasoningTextMember(TypedDict, closed=True):
    reasoningText: "capo_bedrock_agentcore.types.harness_reasoning_text_block.HarnessReasoningTextBlock"


class HarnessReasoningContentBlockRedactedContentMember(TypedDict, closed=True):
    redactedContent: "bytes"


HarnessReasoningContentBlock: TypeAlias = (
    HarnessReasoningContentBlockReasoningTextMember
    | HarnessReasoningContentBlockRedactedContentMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessReasoningContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessReasoningContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "reasoningText" in value:
        import capo_bedrock_agentcore.types.harness_reasoning_text_block

        return {
            "reasoningText": capo_bedrock_agentcore.types.harness_reasoning_text_block._serialize_json(
                value["reasoningText"]
            )
        }
    elif "redactedContent" in value:
        import capo_bedrock_agentcore.types._prelude.blob

        return {
            "redactedContent": capo_bedrock_agentcore.types._prelude.blob._serialize_json(
                value["redactedContent"]
            )
        }
    else:
        raise SerializationError("HarnessReasoningContentBlock: no variant present")
