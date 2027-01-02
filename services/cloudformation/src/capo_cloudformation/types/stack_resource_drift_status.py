"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackResourceDriftStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackResourceDriftStatus: TypeAlias = Literal[
    "IN_SYNC",
    "MODIFIED",
    "DELETED",
    "NOT_CHECKED",
    "UNKNOWN",
    "UNSUPPORTED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: StackResourceDriftStatus) -> str:
    return value


def _from_query_text(text: str) -> StackResourceDriftStatus:
    return cast(StackResourceDriftStatus, text)


def _serialize_query(
    value: StackResourceDriftStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> StackResourceDriftStatus:
    return _from_query_text(el.text or "")
