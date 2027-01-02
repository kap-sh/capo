"""Generated from Smithy shape ``com.amazonaws.ses#ReceiptActionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.receipt_action

ReceiptActionsList: TypeAlias = list["capo_ses.types.receipt_action.ReceiptAction"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ReceiptActionsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.receipt_action

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.receipt_action._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> ReceiptActionsList:
    import capo_ses.types.receipt_action

    out: ReceiptActionsList = []
    for child in el.findall("member"):
        out.append(capo_ses.types.receipt_action._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: ReceiptActionsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_ses.types.receipt_action

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_ses.types.receipt_action._serialize_query(item, pairs, f"{prefix}.{n}")


def _deserialize_query_flat(parent: Element, tag: str) -> ReceiptActionsList:
    import capo_ses.types.receipt_action

    out: ReceiptActionsList = []
    for child in parent.findall(tag):
        out.append(capo_ses.types.receipt_action._deserialize_query(child))
    return out
