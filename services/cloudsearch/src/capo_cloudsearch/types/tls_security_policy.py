"""Generated from Smithy shape ``com.amazonaws.cloudsearch#TLSSecurityPolicy``."""

from typing import Literal, TypeAlias, cast

from capo_cloudsearch._protocol.xml import Element

"""<p>The minimum required TLS version.</p>"""
TLSSecurityPolicy: TypeAlias = Literal[
    "Policy-Min-TLS-1-0-2019-07",
    "Policy-Min-TLS-1-2-2019-07",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TLSSecurityPolicy) -> str:
    return value


def _from_query_text(text: str) -> TLSSecurityPolicy:
    return cast(TLSSecurityPolicy, text)


def _serialize_query(
    value: TLSSecurityPolicy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TLSSecurityPolicy:
    return _from_query_text(el.text or "")
