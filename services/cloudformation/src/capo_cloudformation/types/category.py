"""Generated from Smithy shape ``com.amazonaws.cloudformation#Category``."""

from typing import Literal, TypeAlias

Category: TypeAlias = Literal[
    "REGISTERED",
    "ACTIVATED",
    "THIRD_PARTY",
    "AWS_TYPES",
    "AWS_MANAGED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: Category) -> str:
    return value


def _serialize_query(
    value: Category, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
