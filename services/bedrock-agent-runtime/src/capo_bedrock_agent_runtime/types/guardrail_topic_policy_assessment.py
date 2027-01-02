"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailTopicPolicyAssessment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_topic_list


class GuardrailTopicPolicyAssessment(TypedDict, closed=True):
    topics: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_topic_list.GuardrailTopicList"
    ]
    """<p>The topic details of the policy assessment used in the Guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailTopicPolicyAssessment:
    out: GuardrailTopicPolicyAssessment = {}  # type: ignore[typeddict-item]
    if data.get("topics") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_topic_list

        out["topics"] = (
            capo_bedrock_agent_runtime.types.guardrail_topic_list._deserialize_json(
                data["topics"]
            )
        )
    return out
