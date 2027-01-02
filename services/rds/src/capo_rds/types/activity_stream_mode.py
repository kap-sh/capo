"""Generated from Smithy shape ``com.amazonaws.rds#ActivityStreamMode``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

ActivityStreamMode: TypeAlias = Literal[
    "sync",
    "async",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ActivityStreamMode) -> str:
    return value


def _from_query_text(text: str) -> ActivityStreamMode:
    return cast(ActivityStreamMode, text)


def _serialize_query(
    value: ActivityStreamMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ActivityStreamMode:
    return _from_query_text(el.text or "")
