"""Generated from Smithy shape ``com.amazonaws.ec2#AddressAttributeName``."""

from typing import Literal, TypeAlias

AddressAttributeName: TypeAlias = Literal["domain-name",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: AddressAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: AddressAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
