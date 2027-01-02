"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackSetStatus: TypeAlias = Literal[
    "ACTIVE",
    "DELETED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: StackSetStatus) -> str:
    return value


def _from_query_text(text: str) -> StackSetStatus:
    return cast(StackSetStatus, text)


def _serialize_query(
    value: StackSetStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> StackSetStatus:
    return _from_query_text(el.text or "")
