"""Generated from Smithy shape ``com.amazonaws.ec2#AccountAttributeName``."""

from typing import Literal, TypeAlias

AccountAttributeName: TypeAlias = Literal[
    "supported-platforms",
    "default-vpc",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: AccountAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: AccountAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
