"""Generated from Smithy shape ``com.amazonaws.ses#DeleteReceiptRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule_name
    import capo_ses.types.receipt_rule_set_name


class DeleteReceiptRuleRequest(TypedDict, closed=True):
    rule_set_name: "capo_ses.types.receipt_rule_set_name.ReceiptRuleSetName"
    """<p>The name of the receipt rule set that contains the receipt rule to delete.</p>"""
    rule_name: "capo_ses.types.receipt_rule_name.ReceiptRuleName"
    """<p>The name of the receipt rule to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteReceiptRuleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RuleSetName", str(value["rule_set_name"])))
    pairs.append((f"{key_prefix}RuleName", str(value["rule_name"])))
