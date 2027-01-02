"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningCheckRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_arn
    import capo_bedrock.types.automated_reasoning_policy_definition_rule_id


class AutomatedReasoningCheckRule(TypedDict, closed=True):
    id: NotRequired[
        "capo_bedrock.types.automated_reasoning_policy_definition_rule_id.AutomatedReasoningPolicyDefinitionRuleId"
    ]
    """<p>The unique identifier of the automated reasoning rule.</p>"""
    policy_version_arn: NotRequired[
        "capo_bedrock.types.automated_reasoning_policy_arn.AutomatedReasoningPolicyArn"
    ]
    """<p>The ARN of the automated reasoning policy version that contains this rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedReasoningCheckRule:
    out: AutomatedReasoningCheckRule = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("policyVersionArn") is not None:
        out["policy_version_arn"] = data["policyVersionArn"]
    return out
