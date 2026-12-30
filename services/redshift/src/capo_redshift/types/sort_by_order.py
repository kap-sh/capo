"""Generated from Smithy shape ``com.amazonaws.redshift#SortByOrder``."""

from typing import Literal, TypeAlias

SortByOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsQuery ser/de ---
def to_query_text(value: SortByOrder) -> str:
    return value


def serialize_query(
    value: SortByOrder, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
