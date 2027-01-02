"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRegionalRuleGroupRulesDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_waf_regional_rule_group_rules_action_details
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsWafRegionalRuleGroupRulesDetails(TypedDict, closed=True):
    action: NotRequired[
        "capo_securityhub.types.aws_waf_regional_rule_group_rules_action_details.AwsWafRegionalRuleGroupRulesActionDetails"
    ]
    """<p>The action that WAF should take on a web request when it matches the criteria defined in the rule. </p>"""
    priority: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>If you define more than one rule in a web ACL, WAF evaluates each request against the rules in order based on the value of <code>Priority</code>. </p>"""
    rule_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID for a rule. </p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of rule in the rule group. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRegionalRuleGroupRulesDetails) -> dict:
    out: dict = {}
    if "action" in value:
        import capo_securityhub.types.aws_waf_regional_rule_group_rules_action_details

        out["Action"] = (
            capo_securityhub.types.aws_waf_regional_rule_group_rules_action_details._serialize_json(
                value["action"]
            )
        )
    if "priority" in value:
        out["Priority"] = value["priority"]
    if "rule_id" in value:
        out["RuleId"] = value["rule_id"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsWafRegionalRuleGroupRulesDetails:
    out: AwsWafRegionalRuleGroupRulesDetails = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        import capo_securityhub.types.aws_waf_regional_rule_group_rules_action_details

        out["action"] = (
            capo_securityhub.types.aws_waf_regional_rule_group_rules_action_details._deserialize_json(
                data["Action"]
            )
        )
    if data.get("Priority") is not None:
        out["priority"] = data["Priority"]
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
