"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessContentBlock``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_reasoning_content_block
    import capo_bedrock_agentcore.types.harness_tool_result_block
    import capo_bedrock_agentcore.types.harness_tool_use_block
    import capo_bedrock_agentcore.types.sensitive_text


class HarnessContentBlockTextMember(TypedDict, closed=True):
    text: "capo_bedrock_agentcore.types.sensitive_text.SensitiveText"


class HarnessContentBlockToolUseMember(TypedDict, closed=True):
    toolUse: "capo_bedrock_agentcore.types.harness_tool_use_block.HarnessToolUseBlock"


class HarnessContentBlockToolResultMember(TypedDict, closed=True):
    toolResult: (
        "capo_bedrock_agentcore.types.harness_tool_result_block.HarnessToolResultBlock"
    )


class HarnessContentBlockReasoningContentMember(TypedDict, closed=True):
    reasoningContent: "capo_bedrock_agentcore.types.harness_reasoning_content_block.HarnessReasoningContentBlock"


HarnessContentBlock: TypeAlias = (
    HarnessContentBlockTextMember
    | HarnessContentBlockToolUseMember
    | HarnessContentBlockToolResultMember
    | HarnessContentBlockReasoningContentMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    elif "toolUse" in value:
        import capo_bedrock_agentcore.types.harness_tool_use_block

        return {
            "toolUse": capo_bedrock_agentcore.types.harness_tool_use_block._serialize_json(
                value["toolUse"]
            )
        }
    elif "toolResult" in value:
        import capo_bedrock_agentcore.types.harness_tool_result_block

        return {
            "toolResult": capo_bedrock_agentcore.types.harness_tool_result_block._serialize_json(
                value["toolResult"]
            )
        }
    elif "reasoningContent" in value:
        import capo_bedrock_agentcore.types.harness_reasoning_content_block

        return {
            "reasoningContent": capo_bedrock_agentcore.types.harness_reasoning_content_block._serialize_json(
                value["reasoningContent"]
            )
        }
    else:
        raise SerializationError("HarnessContentBlock: no variant present")


def _redact_sensitive(value: HarnessContentBlock) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    if "toolUse" in value:
        import capo_bedrock_agentcore.types.harness_tool_use_block

        out["toolUse"] = (
            capo_bedrock_agentcore.types.harness_tool_use_block._redact_sensitive(
                value["toolUse"]
            )
        )
    if "toolResult" in value:
        import capo_bedrock_agentcore.types.harness_tool_result_block

        out["toolResult"] = (
            capo_bedrock_agentcore.types.harness_tool_result_block._redact_sensitive(
                value["toolResult"]
            )
        )
    if "reasoningContent" in value:
        out["reasoningContent"] = "*** Sensitive Data Redacted ***"
    return out
