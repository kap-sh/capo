"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContentPolicy``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_content_filters
    import capo_bedrock.types.guardrail_content_filters_tier


class GuardrailContentPolicy(TypedDict, closed=True):
    filters: NotRequired[
        "capo_bedrock.types.guardrail_content_filters.GuardrailContentFilters"
    ]
    """<p>Contains the type of the content filter and how strongly it should apply to prompts and model responses.</p>"""
    tier: NotRequired[
        "capo_bedrock.types.guardrail_content_filters_tier.GuardrailContentFiltersTier"
    ]
    """<p>The tier that your guardrail uses for content filters.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailContentPolicy:
    out: GuardrailContentPolicy = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_bedrock.types.guardrail_content_filters

        out["filters"] = capo_bedrock.types.guardrail_content_filters._deserialize_json(
            data["filters"]
        )
    if data.get("tier") is not None:
        import capo_bedrock.types.guardrail_content_filters_tier

        out["tier"] = (
            capo_bedrock.types.guardrail_content_filters_tier._deserialize_json(
                data["tier"]
            )
        )
    return out


def _redact_sensitive(value: GuardrailContentPolicy) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filters" in value:
        import capo_bedrock.types.guardrail_content_filters

        out["filters"] = capo_bedrock.types.guardrail_content_filters._redact_sensitive(
            value["filters"]
        )
    if "tier" in value:
        import capo_bedrock.types.guardrail_content_filters_tier

        out["tier"] = (
            capo_bedrock.types.guardrail_content_filters_tier._redact_sensitive(
                value["tier"]
            )
        )
    return out
