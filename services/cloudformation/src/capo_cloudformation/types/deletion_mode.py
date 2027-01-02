"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeletionMode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

DeletionMode: TypeAlias = Literal[
    "STANDARD",
    "FORCE_DELETE_STACK",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DeletionMode) -> str:
    return value


def _from_query_text(text: str) -> DeletionMode:
    return cast(DeletionMode, text)


def _serialize_query(
    value: DeletionMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DeletionMode:
    return _from_query_text(el.text or "")
