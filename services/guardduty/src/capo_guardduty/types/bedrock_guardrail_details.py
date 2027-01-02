"""Generated from Smithy shape ``com.amazonaws.guardduty#BedrockGuardrailDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.bedrock_guardrails
    import capo_guardduty.types.content_policy_filters
    import capo_guardduty.types.guardrail_action
    import capo_guardduty.types.guardrail_source
    import capo_guardduty.types.string


class BedrockGuardrailDetails(TypedDict, closed=True):
    guardrail_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ARN of the Bedrock guardrail. This field is deprecated. Use the <code>guardrails</code> list instead.</p>"""
    guardrail_version: NotRequired["capo_guardduty.types.string.String"]
    """<p>The version of the Bedrock guardrail. This field is deprecated. Use the <code>guardrails</code> list instead.</p>"""
    guardrails: NotRequired["capo_guardduty.types.bedrock_guardrails.BedrockGuardrails"]
    """<p>The list of Bedrock guardrails associated with the finding.</p>"""
    guardrail_action: NotRequired[
        "capo_guardduty.types.guardrail_action.GuardrailAction"
    ]
    """<p>Indicates whether the guardrail intervened or not.</p>"""
    guardrail_source: NotRequired[
        "capo_guardduty.types.guardrail_source.GuardrailSource"
    ]
    """<p>Indicates whether the guardrail was applied on the input or output of the model invocation.</p>"""
    content_policy_filters: NotRequired[
        "capo_guardduty.types.content_policy_filters.ContentPolicyFilters"
    ]
    """<p>The list of content policy filters that matched during the guardrail evaluation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BedrockGuardrailDetails:
    out: BedrockGuardrailDetails = {}  # type: ignore[typeddict-item]
    if data.get("guardrailArn") is not None:
        out["guardrail_arn"] = data["guardrailArn"]
    if data.get("guardrailVersion") is not None:
        out["guardrail_version"] = data["guardrailVersion"]
    if data.get("guardrails") is not None:
        import capo_guardduty.types.bedrock_guardrails

        out["guardrails"] = capo_guardduty.types.bedrock_guardrails._deserialize_json(
            data["guardrails"]
        )
    if data.get("guardrailAction") is not None:
        import capo_guardduty.types.guardrail_action

        out["guardrail_action"] = (
            capo_guardduty.types.guardrail_action._deserialize_json(
                data["guardrailAction"]
            )
        )
    if data.get("guardrailSource") is not None:
        import capo_guardduty.types.guardrail_source

        out["guardrail_source"] = (
            capo_guardduty.types.guardrail_source._deserialize_json(
                data["guardrailSource"]
            )
        )
    if data.get("contentPolicyFilters") is not None:
        import capo_guardduty.types.content_policy_filters

        out["content_policy_filters"] = (
            capo_guardduty.types.content_policy_filters._deserialize_json(
                data["contentPolicyFilters"]
            )
        )
    return out
