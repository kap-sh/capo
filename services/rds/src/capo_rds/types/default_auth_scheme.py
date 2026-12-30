"""Generated from Smithy shape ``com.amazonaws.rds#DefaultAuthScheme``."""

from typing import Literal, TypeAlias

DefaultAuthScheme: TypeAlias = Literal[
    "IAM_AUTH",
    "NONE",
]


# --- awsQuery ser/de ---
def to_query_text(value: DefaultAuthScheme) -> str:
    return value


def serialize_query(
    value: DefaultAuthScheme, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
