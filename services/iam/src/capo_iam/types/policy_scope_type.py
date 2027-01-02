"""Generated from Smithy shape ``com.amazonaws.iam#policyScopeType``."""

from typing import Literal, TypeAlias

policyScopeType: TypeAlias = Literal[
    "All",
    "AWS",
    "Local",
]


# --- awsQuery ser/de ---
def _to_query_text(value: policyScopeType) -> str:
    return value


def _serialize_query(
    value: policyScopeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
