"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetFirewallRuleGroupPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_group_policy


class GetFirewallRuleGroupPolicyResponse(TypedDict, closed=True):
    firewall_rule_group_policy: NotRequired[
        "capo_route53resolver.types.firewall_rule_group_policy.FirewallRuleGroupPolicy"
    ]
    """<p>The Identity and Access Management (Amazon Web Services IAM) policy for sharing the specified rule group. You can use the policy to share the rule group using Resource Access Manager (RAM). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetFirewallRuleGroupPolicyResponse:
    out: GetFirewallRuleGroupPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallRuleGroupPolicy") is not None:
        out["firewall_rule_group_policy"] = data["FirewallRuleGroupPolicy"]
    return out
