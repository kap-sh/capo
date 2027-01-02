"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContextualGroundingPolicyAssessment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_contextual_grounding_filters


class GuardrailContextualGroundingPolicyAssessment(TypedDict, closed=True):
    filters: NotRequired[
        "capo_bedrock_runtime.types.guardrail_contextual_grounding_filters.GuardrailContextualGroundingFilters"
    ]
    """<p>The filter details for the guardrails contextual grounding filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailContextualGroundingPolicyAssessment:
    out: GuardrailContextualGroundingPolicyAssessment = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_bedrock_runtime.types.guardrail_contextual_grounding_filters

        out["filters"] = (
            capo_bedrock_runtime.types.guardrail_contextual_grounding_filters._deserialize_json(
                data["filters"]
            )
        )
    return out
