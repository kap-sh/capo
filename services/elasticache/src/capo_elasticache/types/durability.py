"""Generated from Smithy shape ``com.amazonaws.elasticache#Durability``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

Durability: TypeAlias = Literal[
    "default",
    "async",
    "sync",
    "disabled",
]


# --- awsQuery ser/de ---
def _to_query_text(value: Durability) -> str:
    return value


def _from_query_text(text: str) -> Durability:
    return cast(Durability, text)


def _serialize_query(
    value: Durability, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> Durability:
    return _from_query_text(el.text or "")
