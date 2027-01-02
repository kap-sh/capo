"""Generated from Smithy shape ``com.amazonaws.ses#SetReceiptRulePositionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule_name
    import capo_ses.types.receipt_rule_set_name


class SetReceiptRulePositionRequest(TypedDict, closed=True):
    rule_set_name: "capo_ses.types.receipt_rule_set_name.ReceiptRuleSetName"
    """<p>The name of the receipt rule set that contains the receipt rule to reposition.</p>"""
    rule_name: "capo_ses.types.receipt_rule_name.ReceiptRuleName"
    """<p>The name of the receipt rule to reposition.</p>"""
    after: NotRequired["capo_ses.types.receipt_rule_name.ReceiptRuleName"]
    """<p>The name of the receipt rule after which to place the specified receipt rule.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetReceiptRulePositionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RuleSetName", str(value["rule_set_name"])))
    pairs.append((f"{key_prefix}RuleName", str(value["rule_name"])))
    if "after" in value:
        pairs.append((f"{key_prefix}After", str(value["after"])))
