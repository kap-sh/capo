"""Generated from Smithy shape ``com.amazonaws.ses#DescribeReceiptRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule


class DescribeReceiptRuleResponse(TypedDict, closed=True):
    rule: NotRequired["capo_ses.types.receipt_rule.ReceiptRule"]
    """<p>A data structure that contains the specified receipt rule's name, actions, recipients, domains, enabled status, scan status, and Transport Layer Security (TLS) policy.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeReceiptRuleResponse:
    out: DescribeReceiptRuleResponse = {}  # type: ignore[typeddict-item]
    child_rule = el.find("Rule")
    if child_rule is not None:
        import capo_ses.types.receipt_rule

        out["rule"] = capo_ses.types.receipt_rule._deserialize_query(child_rule)
    return out
