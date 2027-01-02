"""Generated from Smithy shape ``com.amazonaws.ec2#PartitionLoadFrequency``."""

from typing import Literal, TypeAlias

PartitionLoadFrequency: TypeAlias = Literal[
    "none",
    "daily",
    "weekly",
    "monthly",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: PartitionLoadFrequency) -> str:
    return value


def _serialize_ec2_query(
    value: PartitionLoadFrequency, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
