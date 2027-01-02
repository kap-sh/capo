"""Generated from Smithy shape ``com.amazonaws.ses#TlsPolicy``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

TlsPolicy: TypeAlias = Literal[
    "Require",
    "Optional",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TlsPolicy) -> str:
    return value


def _from_query_text(text: str) -> TlsPolicy:
    return cast(TlsPolicy, text)


def _serialize_query(
    value: TlsPolicy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TlsPolicy:
    return _from_query_text(el.text or "")
