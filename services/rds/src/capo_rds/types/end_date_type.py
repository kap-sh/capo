"""Generated from Smithy shape ``com.amazonaws.rds#EndDateType``."""

from typing import Literal, TypeAlias

EndDateType: TypeAlias = Literal[
    "unlimited",
    "limited",
]


# --- awsQuery ser/de ---
def to_query_text(value: EndDateType) -> str:
    return value


def serialize_query(
    value: EndDateType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
