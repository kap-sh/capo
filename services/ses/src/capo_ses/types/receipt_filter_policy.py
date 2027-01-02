"""Generated from Smithy shape ``com.amazonaws.ses#ReceiptFilterPolicy``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

ReceiptFilterPolicy: TypeAlias = Literal[
    "Block",
    "Allow",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ReceiptFilterPolicy) -> str:
    return value


def _from_query_text(text: str) -> ReceiptFilterPolicy:
    return cast(ReceiptFilterPolicy, text)


def _serialize_query(
    value: ReceiptFilterPolicy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ReceiptFilterPolicy:
    return _from_query_text(el.text or "")
