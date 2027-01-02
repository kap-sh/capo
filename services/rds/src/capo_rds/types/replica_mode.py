"""Generated from Smithy shape ``com.amazonaws.rds#ReplicaMode``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

ReplicaMode: TypeAlias = Literal[
    "open-read-only",
    "mounted",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ReplicaMode) -> str:
    return value


def _from_query_text(text: str) -> ReplicaMode:
    return cast(ReplicaMode, text)


def _serialize_query(
    value: ReplicaMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ReplicaMode:
    return _from_query_text(el.text or "")
