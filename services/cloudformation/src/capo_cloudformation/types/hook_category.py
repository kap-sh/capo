"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookCategory``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookCategory: TypeAlias = Literal[
    "MANAGED",
    "CUSTOM",
]


# --- awsQuery ser/de ---
def to_query_text(value: HookCategory) -> str:
    return value


def from_query_text(text: str) -> HookCategory:
    return cast(HookCategory, text)


def serialize_query(
    value: HookCategory, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> HookCategory:
    return from_query_text(el.text or "")
