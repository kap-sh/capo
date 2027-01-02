"""Generated from Smithy shape ``com.amazonaws.route53resolver#BatchCreateFirewallRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.batch_create_firewall_rule_errors
    import capo_route53resolver.types.firewall_rules


class BatchCreateFirewallRuleResponse(TypedDict, closed=True):
    created_firewall_rules: NotRequired[
        "capo_route53resolver.types.firewall_rules.FirewallRules"
    ]
    """<p>The firewall rules that were successfully created by the request.</p>"""
    create_errors: NotRequired[
        "capo_route53resolver.types.batch_create_firewall_rule_errors.BatchCreateFirewallRuleErrors"
    ]
    """<p>A list of errors that occurred while creating the firewall rules.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchCreateFirewallRuleResponse:
    out: BatchCreateFirewallRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreatedFirewallRules") is not None:
        import capo_route53resolver.types.firewall_rules

        out["created_firewall_rules"] = (
            capo_route53resolver.types.firewall_rules._deserialize_aws_json_1_1(
                data["CreatedFirewallRules"]
            )
        )
    if data.get("CreateErrors") is not None:
        import capo_route53resolver.types.batch_create_firewall_rule_errors

        out["create_errors"] = (
            capo_route53resolver.types.batch_create_firewall_rule_errors._deserialize_aws_json_1_1(
                data["CreateErrors"]
            )
        )
    return out
