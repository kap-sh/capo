"""Generated from Smithy shape ``com.amazonaws.iam#sortKeyType``."""

from typing import Literal, TypeAlias

sortKeyType: TypeAlias = Literal[
    "SERVICE_NAMESPACE_ASCENDING",
    "SERVICE_NAMESPACE_DESCENDING",
    "LAST_AUTHENTICATED_TIME_ASCENDING",
    "LAST_AUTHENTICATED_TIME_DESCENDING",
]


# --- awsQuery ser/de ---
def _to_query_text(value: sortKeyType) -> str:
    return value


def _serialize_query(
    value: sortKeyType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
