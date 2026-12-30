"""Generated from Smithy shape ``com.amazonaws.ec2#VpnConcentratorType``."""

from typing import Literal, TypeAlias

VpnConcentratorType: TypeAlias = Literal["ipsec.1",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VpnConcentratorType) -> str:
    return value


def serialize_ec2_query(
    value: VpnConcentratorType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
