"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetFirewallRuleGroupPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.arn


class GetFirewallRuleGroupPolicyRequest(TypedDict, closed=True):
    arn: "capo_route53resolver.types.arn.Arn"
    """<p>The ARN (Amazon Resource Name) for the rule group.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetFirewallRuleGroupPolicyRequest) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    return out
