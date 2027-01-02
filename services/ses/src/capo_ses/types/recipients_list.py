"""Generated from Smithy shape ``com.amazonaws.ses#RecipientsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.recipient

RecipientsList: TypeAlias = list["capo_ses.types.recipient.Recipient"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: RecipientsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> RecipientsList:
    out: RecipientsList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: RecipientsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> RecipientsList:
    out: RecipientsList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
