"""Generated from Smithy shape ``com.amazonaws.ses#SNSActionEncoding``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

SNSActionEncoding: TypeAlias = Literal[
    "UTF-8",
    "Base64",
]


# --- awsQuery ser/de ---
def _to_query_text(value: SNSActionEncoding) -> str:
    return value


def _from_query_text(text: str) -> SNSActionEncoding:
    return cast(SNSActionEncoding, text)


def _serialize_query(
    value: SNSActionEncoding, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> SNSActionEncoding:
    return _from_query_text(el.text or "")
