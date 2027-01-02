"""Generated from Smithy shape ``com.amazonaws.wafv2#FirewallManagerStatement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.managed_rule_group_statement
    import capo_wafv2.types.rule_group_reference_statement


class FirewallManagerStatement(TypedDict, closed=True):
    managed_rule_group_statement: NotRequired[
        "capo_wafv2.types.managed_rule_group_statement.ManagedRuleGroupStatement"
    ]
    """<p>A statement used by Firewall Manager to run the rules that are defined in a managed rule group. This is managed by Firewall Manager for an Firewall Manager WAF policy.</p>"""
    rule_group_reference_statement: NotRequired[
        "capo_wafv2.types.rule_group_reference_statement.RuleGroupReferenceStatement"
    ]
    """<p>A statement used by Firewall Manager to run the rules that are defined in a rule group. This is managed by Firewall Manager for an Firewall Manager WAF policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FirewallManagerStatement:
    out: FirewallManagerStatement = {}  # type: ignore[typeddict-item]
    if data.get("ManagedRuleGroupStatement") is not None:
        import capo_wafv2.types.managed_rule_group_statement

        out["managed_rule_group_statement"] = (
            capo_wafv2.types.managed_rule_group_statement._deserialize_aws_json_1_1(
                data["ManagedRuleGroupStatement"]
            )
        )
    if data.get("RuleGroupReferenceStatement") is not None:
        import capo_wafv2.types.rule_group_reference_statement

        out["rule_group_reference_statement"] = (
            capo_wafv2.types.rule_group_reference_statement._deserialize_aws_json_1_1(
                data["RuleGroupReferenceStatement"]
            )
        )
    return out
