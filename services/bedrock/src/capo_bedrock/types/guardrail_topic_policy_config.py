"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailTopicPolicyConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_topics_config
    import capo_bedrock.types.guardrail_topics_tier_config


class GuardrailTopicPolicyConfig(TypedDict, closed=True):
    topics_config: "capo_bedrock.types.guardrail_topics_config.GuardrailTopicsConfig"
    """<p>A list of policies related to topics that the guardrail should deny.</p>"""
    tier_config: NotRequired[
        "capo_bedrock.types.guardrail_topics_tier_config.GuardrailTopicsTierConfig"
    ]
    """<p>The tier that your guardrail uses for denied topic filters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailTopicPolicyConfig) -> dict:
    out: dict = {}
    import capo_bedrock.types.guardrail_topics_config

    out["topicsConfig"] = capo_bedrock.types.guardrail_topics_config._serialize_json(
        value["topics_config"]
    )
    if "tier_config" in value:
        import capo_bedrock.types.guardrail_topics_tier_config

        out["tierConfig"] = (
            capo_bedrock.types.guardrail_topics_tier_config._serialize_json(
                value["tier_config"]
            )
        )
    return out


def _redact_sensitive(value: GuardrailTopicPolicyConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "topics_config" in value:
        import capo_bedrock.types.guardrail_topics_config

        out["topics_config"] = (
            capo_bedrock.types.guardrail_topics_config._redact_sensitive(
                value["topics_config"]
            )
        )
    if "tier_config" in value:
        import capo_bedrock.types.guardrail_topics_tier_config

        out["tier_config"] = (
            capo_bedrock.types.guardrail_topics_tier_config._redact_sensitive(
                value["tier_config"]
            )
        )
    return out
