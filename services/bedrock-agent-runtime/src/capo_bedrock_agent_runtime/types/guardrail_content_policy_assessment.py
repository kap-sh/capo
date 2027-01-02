"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailContentPolicyAssessment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_content_filter_list


class GuardrailContentPolicyAssessment(TypedDict, closed=True):
    filters: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_content_filter_list.GuardrailContentFilterList"
    ]
    """<p>The filter details of the policy assessment used in the Guardrails filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailContentPolicyAssessment:
    out: GuardrailContentPolicyAssessment = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_content_filter_list

        out["filters"] = (
            capo_bedrock_agent_runtime.types.guardrail_content_filter_list._deserialize_json(
                data["filters"]
            )
        )
    return out
