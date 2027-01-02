"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSecurityGroupRulesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.security_group_rule_list
    import capo_ec2.types.string


class DescribeSecurityGroupRulesResult(TypedDict, closed=True):
    security_group_rules: NotRequired[
        "capo_ec2.types.security_group_rule_list.SecurityGroupRuleList"
    ]
    """<p>Information about security group rules.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeSecurityGroupRulesResult:
    out: DescribeSecurityGroupRulesResult = {}  # type: ignore[typeddict-item]
    child_security_group_rules = el.find("securityGroupRuleSet")
    if child_security_group_rules is not None:
        import capo_ec2.types.security_group_rule_list

        out["security_group_rules"] = (
            capo_ec2.types.security_group_rule_list._deserialize_ec2_query(
                child_security_group_rules
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
