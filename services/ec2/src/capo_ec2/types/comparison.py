"""Generated from Smithy shape ``com.amazonaws.ec2#Comparison``."""

from typing import Literal, TypeAlias

Comparison: TypeAlias = Literal[
    "equals",
    "in",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: Comparison) -> str:
    return value


def _serialize_ec2_query(
    value: Comparison, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
