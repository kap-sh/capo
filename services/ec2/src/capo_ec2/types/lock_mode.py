"""Generated from Smithy shape ``com.amazonaws.ec2#LockMode``."""

from typing import Literal, TypeAlias

LockMode: TypeAlias = Literal[
    "compliance",
    "governance",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: LockMode) -> str:
    return value


def serialize_ec2_query(
    value: LockMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
