"""Generated from Smithy shape ``com.amazonaws.ec2#RuleOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.rule_option

RuleOptionList: TypeAlias = list["capo_ec2.types.rule_option.RuleOption"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RuleOptionList:
    import capo_ec2.types.rule_option

    out: RuleOptionList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.rule_option._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> RuleOptionList:
    import capo_ec2.types.rule_option

    out: RuleOptionList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.rule_option._deserialize_ec2_query(child))
    return out
