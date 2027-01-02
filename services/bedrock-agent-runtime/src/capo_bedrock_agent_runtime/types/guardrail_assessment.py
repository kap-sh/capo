"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailAssessment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_content_policy_assessment
    import capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_assessment
    import capo_bedrock_agent_runtime.types.guardrail_topic_policy_assessment
    import capo_bedrock_agent_runtime.types.guardrail_word_policy_assessment


class GuardrailAssessment(TypedDict, closed=True):
    topic_policy: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_topic_policy_assessment.GuardrailTopicPolicyAssessment"
    ]
    """<p>Topic policy details of the Guardrail.</p>"""
    content_policy: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_content_policy_assessment.GuardrailContentPolicyAssessment"
    ]
    """<p>Content policy details of the Guardrail.</p>"""
    word_policy: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_word_policy_assessment.GuardrailWordPolicyAssessment"
    ]
    """<p>Word policy details of the Guardrail.</p>"""
    sensitive_information_policy: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_assessment.GuardrailSensitiveInformationPolicyAssessment"
    ]
    """<p>Sensitive Information policy details of Guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailAssessment:
    out: GuardrailAssessment = {}  # type: ignore[typeddict-item]
    if data.get("topicPolicy") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_topic_policy_assessment

        out["topic_policy"] = (
            capo_bedrock_agent_runtime.types.guardrail_topic_policy_assessment._deserialize_json(
                data["topicPolicy"]
            )
        )
    if data.get("contentPolicy") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_content_policy_assessment

        out["content_policy"] = (
            capo_bedrock_agent_runtime.types.guardrail_content_policy_assessment._deserialize_json(
                data["contentPolicy"]
            )
        )
    if data.get("wordPolicy") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_word_policy_assessment

        out["word_policy"] = (
            capo_bedrock_agent_runtime.types.guardrail_word_policy_assessment._deserialize_json(
                data["wordPolicy"]
            )
        )
    if data.get("sensitiveInformationPolicy") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_assessment

        out["sensitive_information_policy"] = (
            capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_assessment._deserialize_json(
                data["sensitiveInformationPolicy"]
            )
        )
    return out
