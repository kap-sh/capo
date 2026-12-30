"""Generated from Smithy shape ``com.amazonaws.elasticache#AuthTokenUpdateStrategyType``."""

from typing import Literal, TypeAlias

AuthTokenUpdateStrategyType: TypeAlias = Literal[
    "SET",
    "ROTATE",
    "DELETE",
]


# --- awsQuery ser/de ---
def to_query_text(value: AuthTokenUpdateStrategyType) -> str:
    return value


def serialize_query(
    value: AuthTokenUpdateStrategyType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
