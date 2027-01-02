"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchCreateFirewallRuleOutputItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route53globalresolver.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_create_firewall_rule_result


class BatchCreateFirewallRuleOutputItem(TypedDict, closed=True):
    firewall_rule: "capo_route53globalresolver.types.batch_create_firewall_rule_result.BatchCreateFirewallRuleResult"
    """<p>The firewall rule that was created in the batch operation.</p>"""
    code: "int"
    """<p>The HTTP response code for the batch operation result.</p>"""
    message: NotRequired["str"]
    """<p>A message describing the result of the batch operation, including error details if applicable.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchCreateFirewallRuleOutputItem:
    out: BatchCreateFirewallRuleOutputItem = {}  # type: ignore[typeddict-item]
    if data.get("firewallRule") is not None:
        import capo_route53globalresolver.types.batch_create_firewall_rule_result

        out["firewall_rule"] = (
            capo_route53globalresolver.types.batch_create_firewall_rule_result._deserialize_json(
                data["firewallRule"]
            )
        )
    else:
        raise DeserializationError(
            "BatchCreateFirewallRuleOutputItem.firewall_rule required"
        )
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = 0
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
