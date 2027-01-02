"""Generated from Smithy shape ``com.amazonaws.ses#DescribeReceiptRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule_name
    import capo_ses.types.receipt_rule_set_name


class DescribeReceiptRuleRequest(TypedDict, closed=True):
    rule_set_name: "capo_ses.types.receipt_rule_set_name.ReceiptRuleSetName"
    """<p>The name of the receipt rule set that the receipt rule belongs to.</p>"""
    rule_name: "capo_ses.types.receipt_rule_name.ReceiptRuleName"
    """<p>The name of the receipt rule.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeReceiptRuleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RuleSetName", str(value["rule_set_name"])))
    pairs.append((f"{key_prefix}RuleName", str(value["rule_name"])))
