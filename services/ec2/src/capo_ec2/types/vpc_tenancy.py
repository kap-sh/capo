"""Generated from Smithy shape ``com.amazonaws.ec2#VpcTenancy``."""

from typing import Literal, TypeAlias

VpcTenancy: TypeAlias = Literal["default",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VpcTenancy) -> str:
    return value


def serialize_ec2_query(
    value: VpcTenancy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
