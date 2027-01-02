"""Generated from Smithy shape ``com.amazonaws.wafv2#AWSManagedRulesAISecurityRuleSet``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_wafv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wafv2.types.bedrock_guardrails


class AWSManagedRulesAISecurityRuleSet(TypedDict, closed=True):
    bedrock_guardrails: "capo_wafv2.types.bedrock_guardrails.BedrockGuardrails"
    """<p>Specifies whether and how the rule group uses Amazon Bedrock Guardrails. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AWSManagedRulesAISecurityRuleSet) -> dict:
    out: dict = {}
    import capo_wafv2.types.bedrock_guardrails

    out["BedrockGuardrails"] = (
        capo_wafv2.types.bedrock_guardrails._serialize_aws_json_1_1(
            value["bedrock_guardrails"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AWSManagedRulesAISecurityRuleSet:
    out: AWSManagedRulesAISecurityRuleSet = {}  # type: ignore[typeddict-item]
    if data.get("BedrockGuardrails") is not None:
        import capo_wafv2.types.bedrock_guardrails

        out["bedrock_guardrails"] = (
            capo_wafv2.types.bedrock_guardrails._deserialize_aws_json_1_1(
                data["BedrockGuardrails"]
            )
        )
    else:
        raise DeserializationError(
            "AWSManagedRulesAISecurityRuleSet.bedrock_guardrails required"
        )
    return out
