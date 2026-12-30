"""Generated from Smithy shape ``com.amazonaws.ec2#Comparison``."""

from typing import Literal, TypeAlias

Comparison: TypeAlias = Literal[
    "equals",
    "in",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: Comparison) -> str:
    return value


def serialize_ec2_query(
    value: Comparison, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
