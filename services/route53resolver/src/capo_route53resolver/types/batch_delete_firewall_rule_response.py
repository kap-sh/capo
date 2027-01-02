"""Generated from Smithy shape ``com.amazonaws.route53resolver#BatchDeleteFirewallRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.batch_delete_firewall_rule_errors
    import capo_route53resolver.types.firewall_rules


class BatchDeleteFirewallRuleResponse(TypedDict, closed=True):
    deleted_firewall_rules: NotRequired[
        "capo_route53resolver.types.firewall_rules.FirewallRules"
    ]
    """<p>The firewall rules that were successfully deleted by the request.</p>"""
    delete_errors: NotRequired[
        "capo_route53resolver.types.batch_delete_firewall_rule_errors.BatchDeleteFirewallRuleErrors"
    ]
    """<p>A list of errors that occurred while deleting the firewall rules.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteFirewallRuleResponse:
    out: BatchDeleteFirewallRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeletedFirewallRules") is not None:
        import capo_route53resolver.types.firewall_rules

        out["deleted_firewall_rules"] = (
            capo_route53resolver.types.firewall_rules._deserialize_aws_json_1_1(
                data["DeletedFirewallRules"]
            )
        )
    if data.get("DeleteErrors") is not None:
        import capo_route53resolver.types.batch_delete_firewall_rule_errors

        out["delete_errors"] = (
            capo_route53resolver.types.batch_delete_firewall_rule_errors._deserialize_aws_json_1_1(
                data["DeleteErrors"]
            )
        )
    return out
