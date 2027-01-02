"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledActionFilterName``."""

from typing import Literal, TypeAlias

ScheduledActionFilterName: TypeAlias = Literal[
    "cluster-identifier",
    "iam-role",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ScheduledActionFilterName) -> str:
    return value


def _serialize_query(
    value: ScheduledActionFilterName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
