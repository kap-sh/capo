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
def _to_query_text(value: DsnAction) -> str:
    return value


def _serialize_query(
    value: DsnAction, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
