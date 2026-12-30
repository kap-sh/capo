"""Generated from Smithy shape ``com.amazonaws.autoscaling#RetryStrategy``."""

from typing import Literal, TypeAlias

RetryStrategy: TypeAlias = Literal[
    "retry-with-group-configuration",
    "none",
]


# --- awsQuery ser/de ---
def to_query_text(value: RetryStrategy) -> str:
    return value


def serialize_query(
    value: RetryStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
