"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksMessage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_checks_content_block_list
    import capo_bedrock_runtime.types.guardrail_checks_role


class GuardrailChecksMessage(TypedDict, closed=True):
    role: "capo_bedrock_runtime.types.guardrail_checks_role.GuardrailChecksRole"
    """<p>The role of the message sender.</p>"""
    content: "capo_bedrock_runtime.types.guardrail_checks_content_block_list.GuardrailChecksContentBlockList"
    """<p>The content blocks for the message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailChecksMessage) -> dict:
    out: dict = {}
    import capo_bedrock_runtime.types.guardrail_checks_role

    out["role"] = capo_bedrock_runtime.types.guardrail_checks_role._serialize_json(
        value["role"]
    )
    import capo_bedrock_runtime.types.guardrail_checks_content_block_list

    out["content"] = (
        capo_bedrock_runtime.types.guardrail_checks_content_block_list._serialize_json(
            value["content"]
        )
    )
    return out


def _redact_sensitive(value: GuardrailChecksMessage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        import capo_bedrock_runtime.types.guardrail_checks_content_block_list

        out["content"] = (
            capo_bedrock_runtime.types.guardrail_checks_content_block_list._redact_sensitive(
                value["content"]
            )
        )
    return out
