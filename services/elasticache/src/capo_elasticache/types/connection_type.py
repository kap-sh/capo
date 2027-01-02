"""Generated from Smithy shape ``com.amazonaws.elasticache#ConnectionType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ConnectionType: TypeAlias = Literal[
    "vpc",
    "public",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ConnectionType) -> str:
    return value


def _from_query_text(text: str) -> ConnectionType:
    return cast(ConnectionType, text)


def _serialize_query(
    value: ConnectionType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ConnectionType:
    return _from_query_text(el.text or "")
