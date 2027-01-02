"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContextualGroundingPolicyConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_contextual_grounding_filters_config
    import capo_bedrock.types.guardrail_contextual_grounding_tier_config


class GuardrailContextualGroundingPolicyConfig(TypedDict, closed=True):
    filters_config: "capo_bedrock.types.guardrail_contextual_grounding_filters_config.GuardrailContextualGroundingFiltersConfig"
    """<p>The filter configuration details for the guardrails contextual grounding policy.</p>"""
    tier_config: NotRequired[
        "capo_bedrock.types.guardrail_contextual_grounding_tier_config.GuardrailContextualGroundingTierConfig"
    ]
    """<p>The tier that your guardrail uses for contextual grounding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContextualGroundingPolicyConfig) -> dict:
    out: dict = {}
    import capo_bedrock.types.guardrail_contextual_grounding_filters_config

    out["filtersConfig"] = (
        capo_bedrock.types.guardrail_contextual_grounding_filters_config._serialize_json(
            value["filters_config"]
        )
    )
    if "tier_config" in value:
        import capo_bedrock.types.guardrail_contextual_grounding_tier_config

        out["tierConfig"] = (
            capo_bedrock.types.guardrail_contextual_grounding_tier_config._serialize_json(
                value["tier_config"]
            )
        )
    return out


def _redact_sensitive(
    value: GuardrailContextualGroundingPolicyConfig,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filters_config" in value:
        import capo_bedrock.types.guardrail_contextual_grounding_filters_config

        out["filters_config"] = (
            capo_bedrock.types.guardrail_contextual_grounding_filters_config._redact_sensitive(
                value["filters_config"]
            )
        )
    if "tier_config" in value:
        import capo_bedrock.types.guardrail_contextual_grounding_tier_config

        out["tier_config"] = (
            capo_bedrock.types.guardrail_contextual_grounding_tier_config._redact_sensitive(
                value["tier_config"]
            )
        )
    return out
