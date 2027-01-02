"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailTopic``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_topic_policy_action
    import capo_bedrock_agent_runtime.types.guardrail_topic_type


class GuardrailTopic(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name details on a specific topic in the Guardrail.</p>"""
    type: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_topic_type.GuardrailTopicType"
    ]
    """<p>The type details on a specific topic in the Guardrail.</p>"""
    action: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_topic_policy_action.GuardrailTopicPolicyAction"
    ]
    """<p>The action details on a specific topic in the Guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailTopic:
    out: GuardrailTopic = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_topic_type

        out["type"] = (
            capo_bedrock_agent_runtime.types.guardrail_topic_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("action") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_topic_policy_action

        out["action"] = (
            capo_bedrock_agent_runtime.types.guardrail_topic_policy_action._deserialize_json(
                data["action"]
            )
        )
    return out
