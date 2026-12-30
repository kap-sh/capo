"""Generated from Smithy shape ``com.amazonaws.ses#DsnAction``."""

from typing import Literal, TypeAlias

DsnAction: TypeAlias = Literal[
    "failed",
    "delayed",
    "delivered",
    "relayed",
    "expanded",
]


# --- awsQuery ser/de ---
def to_query_text(value: DsnAction) -> str:
    return value


def serialize_query(
    value: DsnAction, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
