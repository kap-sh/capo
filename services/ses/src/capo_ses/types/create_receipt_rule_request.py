"""Generated from Smithy shape ``com.amazonaws.ses#CreateReceiptRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule
    import capo_ses.types.receipt_rule_name
    import capo_ses.types.receipt_rule_set_name


class CreateReceiptRuleRequest(TypedDict, closed=True):
    rule_set_name: "capo_ses.types.receipt_rule_set_name.ReceiptRuleSetName"
    """<p>The name of the rule set where the receipt rule is added.</p>"""
    after: NotRequired["capo_ses.types.receipt_rule_name.ReceiptRuleName"]
    """<p>The name of an existing rule after which the new rule is placed. If this parameter is null, the new rule is inserted at the beginning of the rule list.</p>"""
    rule: "capo_ses.types.receipt_rule.ReceiptRule"
    """<p>A data structure that contains the specified rule's name, actions, recipients, domains, enabled status, scan status, and TLS policy.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateReceiptRuleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RuleSetName", str(value["rule_set_name"])))
    if "after" in value:
        pairs.append((f"{key_prefix}After", str(value["after"])))
    import capo_ses.types.receipt_rule

    capo_ses.types.receipt_rule._serialize_query(
        value["rule"], pairs, f"{key_prefix}Rule"
    )
