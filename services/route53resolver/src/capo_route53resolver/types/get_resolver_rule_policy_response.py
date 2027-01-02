"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverRulePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_rule_policy


class GetResolverRulePolicyResponse(TypedDict, closed=True):
    resolver_rule_policy: NotRequired[
        "capo_route53resolver.types.resolver_rule_policy.ResolverRulePolicy"
    ]
    """<p>The Resolver rule policy for the rule that you specified in a <code>GetResolverRulePolicy</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverRulePolicyResponse:
    out: GetResolverRulePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverRulePolicy") is not None:
        out["resolver_rule_policy"] = data["ResolverRulePolicy"]
    return out
