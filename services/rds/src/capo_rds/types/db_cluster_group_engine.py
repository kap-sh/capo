"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupEngine``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBClusterGroupEngine: TypeAlias = Literal[
    "aurora-postgresql",
    "aurora-mysql",
]


# --- awsQuery ser/de ---
def to_query_text(value: DBClusterGroupEngine) -> str:
    return value


def from_query_text(text: str) -> DBClusterGroupEngine:
    return cast(DBClusterGroupEngine, text)


def serialize_query(
    value: DBClusterGroupEngine, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> DBClusterGroupEngine:
    return from_query_text(el.text or "")
