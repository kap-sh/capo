"""Generated from Smithy shape ``com.amazonaws.ec2#Affinity``."""

from typing import Literal, TypeAlias

Affinity: TypeAlias = Literal[
    "default",
    "host",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: Affinity) -> str:
    return value


def serialize_ec2_query(
    value: Affinity, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
