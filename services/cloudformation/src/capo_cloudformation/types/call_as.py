"""Generated from Smithy shape ``com.amazonaws.cloudformation#CallAs``."""

from typing import Literal, TypeAlias

CallAs: TypeAlias = Literal[
    "SELF",
    "DELEGATED_ADMIN",
]


# --- awsQuery ser/de ---
def to_query_text(value: CallAs) -> str:
    return value


def serialize_query(value: CallAs, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, to_query_text(value)))
