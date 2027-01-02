"""Generated from Smithy shape ``com.amazonaws.iot#GetTopicRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.rule_arn
    import capo_iot.types.topic_rule


class GetTopicRuleResponse(TypedDict, closed=True):
    rule_arn: NotRequired["capo_iot.types.rule_arn.RuleArn"]
    """<p>The rule ARN.</p>"""
    rule: NotRequired["capo_iot.types.topic_rule.TopicRule"]
    """<p>The rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTopicRuleResponse:
    out: GetTopicRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ruleArn") is not None:
        out["rule_arn"] = data["ruleArn"]
    if data.get("rule") is not None:
        import capo_iot.types.topic_rule

        out["rule"] = capo_iot.types.topic_rule._deserialize_json(data["rule"])
    return out
