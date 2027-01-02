"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContentFilterConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_content_filter_action
    import capo_bedrock.types.guardrail_content_filter_type
    import capo_bedrock.types.guardrail_filter_strength
    import capo_bedrock.types.guardrail_modalities


class GuardrailContentFilterConfig(TypedDict, closed=True):
    type: "capo_bedrock.types.guardrail_content_filter_type.GuardrailContentFilterType"
    """<p>The harmful category that the content filter is applied to.</p>"""
    input_strength: (
        "capo_bedrock.types.guardrail_filter_strength.GuardrailFilterStrength"
    )
    """<p>The strength of the content filter to apply to prompts. As you increase the filter strength, the likelihood of filtering harmful content increases and the probability of seeing harmful content in your application reduces.</p>"""
    output_strength: (
        "capo_bedrock.types.guardrail_filter_strength.GuardrailFilterStrength"
    )
    """<p>The strength of the content filter to apply to model responses. As you increase the filter strength, the likelihood of filtering harmful content increases and the probability of seeing harmful content in your application reduces.</p>"""
    input_modalities: NotRequired[
        "capo_bedrock.types.guardrail_modalities.GuardrailModalities"
    ]
    """<p>The input modalities selected for the guardrail content filter configuration.</p>"""
    output_modalities: NotRequired[
        "capo_bedrock.types.guardrail_modalities.GuardrailModalities"
    ]
    """<p>The output modalities selected for the guardrail content filter configuration.</p>"""
    input_action: NotRequired[
        "capo_bedrock.types.guardrail_content_filter_action.GuardrailContentFilterAction"
    ]
    """<p>Specifies the action to take when harmful content is detected. Supported values include:</p> <ul> <li> <p> <code>BLOCK</code> – Block the content and replace it with blocked messaging.</p> </li> <li> <p> <code>NONE</code> – Take no action but return detection information in the trace response.</p> </li> </ul>"""
    output_action: NotRequired[
        "capo_bedrock.types.guardrail_content_filter_action.GuardrailContentFilterAction"
    ]
    """<p>Specifies the action to take when harmful content is detected in the output. Supported values include:</p> <ul> <li> <p> <code>BLOCK</code> – Block the content and replace it with blocked messaging.</p> </li> <li> <p> <code>NONE</code> – Take no action but return detection information in the trace response.</p> </li> </ul>"""
    input_enabled: NotRequired["bool"]
    """<p>Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response.</p>"""
    output_enabled: NotRequired["bool"]
    """<p>Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the evaluation. The evaluation doesn't appear in the response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContentFilterConfig) -> dict:
    out: dict = {}
    import capo_bedrock.types.guardrail_content_filter_type

    out["type"] = capo_bedrock.types.guardrail_content_filter_type._serialize_json(
        value["type"]
    )
    import capo_bedrock.types.guardrail_filter_strength

    out["inputStrength"] = capo_bedrock.types.guardrail_filter_strength._serialize_json(
        value["input_strength"]
    )
    import capo_bedrock.types.guardrail_filter_strength

    out["outputStrength"] = (
        capo_bedrock.types.guardrail_filter_strength._serialize_json(
            value["output_strength"]
        )
    )
    if "input_modalities" in value:
        import capo_bedrock.types.guardrail_modalities

        out["inputModalities"] = (
            capo_bedrock.types.guardrail_modalities._serialize_json(
                value["input_modalities"]
            )
        )
    if "output_modalities" in value:
        import capo_bedrock.types.guardrail_modalities

        out["outputModalities"] = (
            capo_bedrock.types.guardrail_modalities._serialize_json(
                value["output_modalities"]
            )
        )
    if "input_action" in value:
        import capo_bedrock.types.guardrail_content_filter_action

        out["inputAction"] = (
            capo_bedrock.types.guardrail_content_filter_action._serialize_json(
                value["input_action"]
            )
        )
    if "output_action" in value:
        import capo_bedrock.types.guardrail_content_filter_action

        out["outputAction"] = (
            capo_bedrock.types.guardrail_content_filter_action._serialize_json(
                value["output_action"]
            )
        )
    if "input_enabled" in value:
        out["inputEnabled"] = value["input_enabled"]
    if "output_enabled" in value:
        out["outputEnabled"] = value["output_enabled"]
    return out


def _redact_sensitive(value: GuardrailContentFilterConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input_modalities" in value:
        import capo_bedrock.types.guardrail_modalities

        out["input_modalities"] = (
            capo_bedrock.types.guardrail_modalities._redact_sensitive(
                value["input_modalities"]
            )
        )
    if "output_modalities" in value:
        import capo_bedrock.types.guardrail_modalities

        out["output_modalities"] = (
            capo_bedrock.types.guardrail_modalities._redact_sensitive(
                value["output_modalities"]
            )
        )
    if "input_action" in value:
        out["input_action"] = "*** Sensitive Data Redacted ***"
    if "output_action" in value:
        out["output_action"] = "*** Sensitive Data Redacted ***"
    return out
