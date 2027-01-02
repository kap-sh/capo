"""Generated from Smithy shape ``com.amazonaws.ses#ReceiptFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.receipt_filter

ReceiptFilterList: TypeAlias = list["capo_ses.types.receipt_filter.ReceiptFilter"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReceiptFilterList:
    import capo_ses.types.receipt_filter

    out: ReceiptFilterList = []
    for child in el.findall("member"):
        out.append(capo_ses.types.receipt_filter._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ReceiptFilterList:
    import capo_ses.types.receipt_filter

    out: ReceiptFilterList = []
    for child in parent.findall(tag):
        out.append(capo_ses.types.receipt_filter._deserialize_query(child))
    return out
