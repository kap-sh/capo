"""Generated from Smithy shape ``com.amazonaws.cloudformation#CallAs``."""

from typing import Literal, TypeAlias

CallAs: TypeAlias = Literal[
    "SELF",
    "DELEGATED_ADMIN",
]


# --- awsQuery ser/de ---
def _to_query_text(value: CallAs) -> str:
    return value


def _serialize_query(value: CallAs, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, _to_query_text(value)))
