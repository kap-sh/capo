"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailManagedWord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_managed_word_type
    import capo_bedrock_agent_runtime.types.guardrail_word_policy_action


class GuardrailManagedWord(TypedDict, closed=True):
    match: NotRequired["str"]
    """<p>The match details for the managed word filter in the Guardrail.</p>"""
    type: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_managed_word_type.GuardrailManagedWordType"
    ]
    """<p>The type details for the managed word filter in the Guardrail.</p>"""
    action: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_word_policy_action.GuardrailWordPolicyAction"
    ]
    """<p>The action details for the managed word filter in the Guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailManagedWord:
    out: GuardrailManagedWord = {}  # type: ignore[typeddict-item]
    if data.get("match") is not None:
        out["match"] = data["match"]
    if data.get("type") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_managed_word_type

        out["type"] = (
            capo_bedrock_agent_runtime.types.guardrail_managed_word_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("action") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_word_policy_action

        out["action"] = (
            capo_bedrock_agent_runtime.types.guardrail_word_policy_action._deserialize_json(
                data["action"]
            )
        )
    return out
