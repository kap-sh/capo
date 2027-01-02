"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchDeleteFirewallRuleOutputItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route53globalresolver.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_delete_firewall_rule_result


class BatchDeleteFirewallRuleOutputItem(TypedDict, closed=True):
    firewall_rule: "capo_route53globalresolver.types.batch_delete_firewall_rule_result.BatchDeleteFirewallRuleResult"
    """<p>The firewall rule that was deleted in the batch operation.</p>"""
    code: "int"
    """<p>The response code for the delete operation.</p>"""
    message: NotRequired["str"]
    """<p>The response message for the delete operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDeleteFirewallRuleOutputItem:
    out: BatchDeleteFirewallRuleOutputItem = {}  # type: ignore[typeddict-item]
    if data.get("firewallRule") is not None:
        import capo_route53globalresolver.types.batch_delete_firewall_rule_result

        out["firewall_rule"] = (
            capo_route53globalresolver.types.batch_delete_firewall_rule_result._deserialize_json(
                data["firewallRule"]
            )
        )
    else:
        raise DeserializationError(
            "BatchDeleteFirewallRuleOutputItem.firewall_rule required"
        )
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = 0
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
