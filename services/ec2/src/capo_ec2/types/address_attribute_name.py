"""Generated from Smithy shape ``com.amazonaws.ec2#AddressAttributeName``."""

from typing import Literal, TypeAlias

AddressAttributeName: TypeAlias = Literal["domain-name",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: AddressAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: AddressAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
