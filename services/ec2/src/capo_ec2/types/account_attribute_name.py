"""Generated from Smithy shape ``com.amazonaws.ec2#AccountAttributeName``."""

from typing import Literal, TypeAlias

AccountAttributeName: TypeAlias = Literal[
    "supported-platforms",
    "default-vpc",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AccountAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: AccountAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
