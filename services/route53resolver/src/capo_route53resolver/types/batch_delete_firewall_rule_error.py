"""Generated from Smithy shape ``com.amazonaws.route53resolver#BatchDeleteFirewallRuleError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.delete_firewall_rule_entry
    import capo_route53resolver.types.string


class BatchDeleteFirewallRuleError(TypedDict, closed=True):
    firewall_rule: NotRequired[
        "capo_route53resolver.types.delete_firewall_rule_entry.DeleteFirewallRuleEntry"
    ]
    """<p>The firewall rule entry that caused the error.</p>"""
    code: NotRequired["capo_route53resolver.types.string.String"]
    """<p>The error code for the failure.</p>"""
    message: NotRequired["capo_route53resolver.types.string.String"]
    """<p>A message that provides details about the error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteFirewallRuleError:
    out: BatchDeleteFirewallRuleError = {}  # type: ignore[typeddict-item]
    if data.get("FirewallRule") is not None:
        import capo_route53resolver.types.delete_firewall_rule_entry

        out["firewall_rule"] = (
            capo_route53resolver.types.delete_firewall_rule_entry._deserialize_aws_json_1_1(
                data["FirewallRule"]
            )
        )
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
