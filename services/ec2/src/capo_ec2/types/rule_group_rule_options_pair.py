"""Generated from Smithy shape ``com.amazonaws.ec2#RuleGroupRuleOptionsPair``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.resource_arn
    import capo_ec2.types.rule_option_list


class RuleGroupRuleOptionsPair(TypedDict, closed=True):
    rule_group_arn: NotRequired["capo_ec2.types.resource_arn.ResourceArn"]
    """<p>The ARN of the rule group.</p>"""
    rule_options: NotRequired["capo_ec2.types.rule_option_list.RuleOptionList"]
    """<p>The rule options.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RuleGroupRuleOptionsPair:
    out: RuleGroupRuleOptionsPair = {}  # type: ignore[typeddict-item]
    child_rule_group_arn = el.find("ruleGroupArn")
    if child_rule_group_arn is not None:
        out["rule_group_arn"] = str(child_rule_group_arn.text or "")
    child_rule_options = el.find("ruleOptionSet")
    if child_rule_options is not None:
        import capo_ec2.types.rule_option_list

        out["rule_options"] = capo_ec2.types.rule_option_list._deserialize_ec2_query(
            child_rule_options
        )
    return out
