"""Generated from Smithy shape ``com.amazonaws.ec2#RuleGroupRuleOptionsPairList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.rule_group_rule_options_pair

RuleGroupRuleOptionsPairList: TypeAlias = list[
    "capo_ec2.types.rule_group_rule_options_pair.RuleGroupRuleOptionsPair"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RuleGroupRuleOptionsPairList:
    import capo_ec2.types.rule_group_rule_options_pair

    out: RuleGroupRuleOptionsPairList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.rule_group_rule_options_pair._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> RuleGroupRuleOptionsPairList:
    import capo_ec2.types.rule_group_rule_options_pair

    out: RuleGroupRuleOptionsPairList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.rule_group_rule_options_pair._deserialize_ec2_query(child)
        )
    return out
