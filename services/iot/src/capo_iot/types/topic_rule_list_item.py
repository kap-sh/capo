"""Generated from Smithy shape ``com.amazonaws.iot#TopicRuleListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.created_at_date
    import capo_iot.types.is_disabled
    import capo_iot.types.rule_arn
    import capo_iot.types.rule_name
    import capo_iot.types.topic_pattern


class TopicRuleListItem(TypedDict, closed=True):
    rule_arn: NotRequired["capo_iot.types.rule_arn.RuleArn"]
    """<p>The rule ARN.</p>"""
    rule_name: NotRequired["capo_iot.types.rule_name.RuleName"]
    """<p>The name of the rule.</p>"""
    topic_pattern: NotRequired["capo_iot.types.topic_pattern.TopicPattern"]
    """<p>The pattern for the topic names that apply.</p>"""
    created_at: NotRequired["capo_iot.types.created_at_date.CreatedAtDate"]
    """<p>The date and time the rule was created.</p>"""
    rule_disabled: NotRequired["capo_iot.types.is_disabled.IsDisabled"]
    """<p>Specifies whether the rule is disabled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TopicRuleListItem:
    out: TopicRuleListItem = {}  # type: ignore[typeddict-item]
    if data.get("ruleArn") is not None:
        out["rule_arn"] = data["ruleArn"]
    if data.get("ruleName") is not None:
        out["rule_name"] = data["ruleName"]
    if data.get("topicPattern") is not None:
        out["topic_pattern"] = data["topicPattern"]
    if data.get("createdAt") is not None:
        import capo_iot.types.created_at_date

        out["created_at"] = capo_iot.types.created_at_date._deserialize_json(
            data["createdAt"]
        )
    if data.get("ruleDisabled") is not None:
        out["rule_disabled"] = data["ruleDisabled"]
    return out
