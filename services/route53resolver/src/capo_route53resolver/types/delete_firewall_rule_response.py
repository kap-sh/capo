"""Generated from Smithy shape ``com.amazonaws.route53resolver#DeleteFirewallRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule


class DeleteFirewallRuleResponse(TypedDict, closed=True):
    firewall_rule: NotRequired["capo_route53resolver.types.firewall_rule.FirewallRule"]
    """<p>The specification for the firewall rule that you just deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteFirewallRuleResponse:
    out: DeleteFirewallRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallRule") is not None:
        import capo_route53resolver.types.firewall_rule

        out["firewall_rule"] = (
            capo_route53resolver.types.firewall_rule._deserialize_aws_json_1_1(
                data["FirewallRule"]
            )
        )
    return out
