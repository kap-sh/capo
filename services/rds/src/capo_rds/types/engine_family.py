"""Generated from Smithy shape ``com.amazonaws.rds#EngineFamily``."""

from typing import Literal, TypeAlias

EngineFamily: TypeAlias = Literal[
    "MYSQL",
    "POSTGRESQL",
    "SQLSERVER",
]


# --- awsQuery ser/de ---
def to_query_text(value: EngineFamily) -> str:
    return value


def serialize_query(
    value: EngineFamily, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
