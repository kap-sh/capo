"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContextualGroundingTierConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_contextual_grounding_tier_name


class GuardrailContextualGroundingTierConfig(TypedDict, closed=True):
    tier_name: "capo_bedrock.types.guardrail_contextual_grounding_tier_name.GuardrailContextualGroundingTierName"
    """<p>The tier that your guardrail uses for contextual grounding. Valid values include:</p> <ul> <li> <p> <code>CLASSIC</code> tier – Provides established contextual grounding functionality supporting English, French, and Spanish languages.</p> </li> <li> <p> <code>STANDARD</code> tier – Provides a more robust solution than the <code>CLASSIC</code> tier, with support for reasoning, conversational content and more comprehensive language support. This tier requires that your guardrail use <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html">cross-Region inference</a>.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContextualGroundingTierConfig) -> dict:
    out: dict = {}
    import capo_bedrock.types.guardrail_contextual_grounding_tier_name

    out["tierName"] = (
        capo_bedrock.types.guardrail_contextual_grounding_tier_name._serialize_json(
            value["tier_name"]
        )
    )
    return out


def _redact_sensitive(value: GuardrailContextualGroundingTierConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tier_name" in value:
        out["tier_name"] = "*** Sensitive Data Redacted ***"
    return out
