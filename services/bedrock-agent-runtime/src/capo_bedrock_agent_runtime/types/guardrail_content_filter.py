"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailContentFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_content_filter_confidence
    import capo_bedrock_agent_runtime.types.guardrail_content_filter_type
    import capo_bedrock_agent_runtime.types.guardrail_content_policy_action


class GuardrailContentFilter(TypedDict, closed=True):
    type: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_content_filter_type.GuardrailContentFilterType"
    ]
    """<p>The type of content detected in the filter by the Guardrail.</p>"""
    confidence: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_content_filter_confidence.GuardrailContentFilterConfidence"
    ]
    """<p>The confidence level regarding the content detected in the filter by the Guardrail.</p>"""
    action: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_content_policy_action.GuardrailContentPolicyAction"
    ]
    """<p>The action placed on the content by the Guardrail filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailContentFilter:
    out: GuardrailContentFilter = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_content_filter_type

        out["type"] = (
            capo_bedrock_agent_runtime.types.guardrail_content_filter_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("confidence") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_content_filter_confidence

        out["confidence"] = (
            capo_bedrock_agent_runtime.types.guardrail_content_filter_confidence._deserialize_json(
                data["confidence"]
            )
        )
    if data.get("action") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_content_policy_action

        out["action"] = (
            capo_bedrock_agent_runtime.types.guardrail_content_policy_action._deserialize_json(
                data["action"]
            )
        )
    return out
