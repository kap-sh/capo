"""Generated from Smithy shape ``com.amazonaws.cloudformation#Visibility``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

Visibility: TypeAlias = Literal[
    "PUBLIC",
    "PRIVATE",
    "ORG",
]


# --- awsQuery ser/de ---
def _to_query_text(value: Visibility) -> str:
    return value


def _from_query_text(text: str) -> Visibility:
    return cast(Visibility, text)


def _serialize_query(
    value: Visibility, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> Visibility:
    return _from_query_text(el.text or "")
