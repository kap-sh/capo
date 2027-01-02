"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContextualGroundingPolicy``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_contextual_grounding_filters
    import capo_bedrock.types.guardrail_contextual_grounding_tier


class GuardrailContextualGroundingPolicy(TypedDict, closed=True):
    filters: "capo_bedrock.types.guardrail_contextual_grounding_filters.GuardrailContextualGroundingFilters"
    """<p>The filter details for the guardrails contextual grounding policy.</p>"""
    tier: NotRequired[
        "capo_bedrock.types.guardrail_contextual_grounding_tier.GuardrailContextualGroundingTier"
    ]
    """<p>The tier that your guardrail uses for contextual grounding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailContextualGroundingPolicy:
    out: GuardrailContextualGroundingPolicy = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_bedrock.types.guardrail_contextual_grounding_filters

        out["filters"] = (
            capo_bedrock.types.guardrail_contextual_grounding_filters._deserialize_json(
                data["filters"]
            )
        )
    else:
        out["filters"] = []
    if data.get("tier") is not None:
        import capo_bedrock.types.guardrail_contextual_grounding_tier

        out["tier"] = (
            capo_bedrock.types.guardrail_contextual_grounding_tier._deserialize_json(
                data["tier"]
            )
        )
    return out


def _redact_sensitive(value: GuardrailContextualGroundingPolicy) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filters" in value:
        import capo_bedrock.types.guardrail_contextual_grounding_filters

        out["filters"] = (
            capo_bedrock.types.guardrail_contextual_grounding_filters._redact_sensitive(
                value["filters"]
            )
        )
    if "tier" in value:
        import capo_bedrock.types.guardrail_contextual_grounding_tier

        out["tier"] = (
            capo_bedrock.types.guardrail_contextual_grounding_tier._redact_sensitive(
                value["tier"]
            )
        )
    return out
