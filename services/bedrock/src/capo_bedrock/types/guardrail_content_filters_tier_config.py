"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContentFiltersTierConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_content_filters_tier_name


class GuardrailContentFiltersTierConfig(TypedDict, closed=True):
    tier_name: "capo_bedrock.types.guardrail_content_filters_tier_name.GuardrailContentFiltersTierName"
    """<p>The tier that your guardrail uses for content filters. Valid values include:</p> <ul> <li> <p> <code>CLASSIC</code> tier – Provides established guardrails functionality supporting English, French, and Spanish languages.</p> </li> <li> <p> <code>STANDARD</code> tier – Provides a more robust solution than the <code>CLASSIC</code> tier and has more comprehensive language support. This tier requires that your guardrail use <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html">cross-Region inference</a>.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContentFiltersTierConfig) -> dict:
    out: dict = {}
    import capo_bedrock.types.guardrail_content_filters_tier_name

    out["tierName"] = (
        capo_bedrock.types.guardrail_content_filters_tier_name._serialize_json(
            value["tier_name"]
        )
    )
    return out


def _redact_sensitive(value: GuardrailContentFiltersTierConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tier_name" in value:
        out["tier_name"] = "*** Sensitive Data Redacted ***"
    return out
