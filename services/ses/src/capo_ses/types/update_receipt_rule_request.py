"""Generated from Smithy shape ``com.amazonaws.ses#UpdateReceiptRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule
    import capo_ses.types.receipt_rule_set_name


class UpdateReceiptRuleRequest(TypedDict, closed=True):
    rule_set_name: "capo_ses.types.receipt_rule_set_name.ReceiptRuleSetName"
    """<p>The name of the receipt rule set that the receipt rule belongs to.</p>"""
    rule: "capo_ses.types.receipt_rule.ReceiptRule"
    """<p>A data structure that contains the updated receipt rule information.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateReceiptRuleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RuleSetName", str(value["rule_set_name"])))
    import capo_ses.types.receipt_rule

    capo_ses.types.receipt_rule._serialize_query(
        value["rule"], pairs, f"{key_prefix}Rule"
    )
