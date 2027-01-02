"""Generated from Smithy shape ``com.amazonaws.redshift#SortByOrder``."""

from typing import Literal, TypeAlias

SortByOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsQuery ser/de ---
def _to_query_text(value: SortByOrder) -> str:
    return value


def _serialize_query(
    value: SortByOrder, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
