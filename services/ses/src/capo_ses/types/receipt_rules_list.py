"""Generated from Smithy shape ``com.amazonaws.ses#ReceiptRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule

ReceiptRulesList: TypeAlias = list["capo_ses.types.receipt_rule.ReceiptRule"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReceiptRulesList:
    import capo_ses.types.receipt_rule

    out: ReceiptRulesList = []
    for child in el.findall("member"):
        out.append(capo_ses.types.receipt_rule._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ReceiptRulesList:
    import capo_ses.types.receipt_rule

    out: ReceiptRulesList = []
    for child in parent.findall(tag):
        out.append(capo_ses.types.receipt_rule._deserialize_query(child))
    return out
