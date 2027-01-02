"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailRegexFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_action


class GuardrailRegexFilter(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name details for the regex filter used in the Guardrail.</p>"""
    regex: NotRequired["str"]
    """<p>The regex details for the regex filter used in the Guardrail.</p>"""
    match: NotRequired["str"]
    """<p>The match details for the regex filter used in the Guardrail.</p>"""
    action: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_action.GuardrailSensitiveInformationPolicyAction"
    ]
    """<p>The action details for the regex filter used in the Guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailRegexFilter:
    out: GuardrailRegexFilter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("regex") is not None:
        out["regex"] = data["regex"]
    if data.get("match") is not None:
        out["match"] = data["match"]
    if data.get("action") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_action

        out["action"] = (
            capo_bedrock_agent_runtime.types.guardrail_sensitive_information_policy_action._deserialize_json(
                data["action"]
            )
        )
    return out
