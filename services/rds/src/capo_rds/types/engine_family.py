"""Generated from Smithy shape ``com.amazonaws.rds#EngineFamily``."""

from typing import Literal, TypeAlias

EngineFamily: TypeAlias = Literal[
    "MYSQL",
    "POSTGRESQL",
    "SQLSERVER",
]


# --- awsQuery ser/de ---
def _to_query_text(value: EngineFamily) -> str:
    return value


def _serialize_query(
    value: EngineFamily, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
