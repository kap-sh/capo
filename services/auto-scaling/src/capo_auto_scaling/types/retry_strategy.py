"""Generated from Smithy shape ``com.amazonaws.autoscaling#RetryStrategy``."""

from typing import Literal, TypeAlias

RetryStrategy: TypeAlias = Literal[
    "retry-with-group-configuration",
    "none",
]


# --- awsQuery ser/de ---
def _to_query_text(value: RetryStrategy) -> str:
    return value


def _serialize_query(
    value: RetryStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
