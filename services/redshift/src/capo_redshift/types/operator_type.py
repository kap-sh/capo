"""Generated from Smithy shape ``com.amazonaws.redshift#OperatorType``."""

from typing import Literal, TypeAlias

OperatorType: TypeAlias = Literal[
    "eq",
    "lt",
    "gt",
    "le",
    "ge",
    "in",
    "between",
]


# --- awsQuery ser/de ---
def to_query_text(value: OperatorType) -> str:
    return value


def serialize_query(
    value: OperatorType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
