"""Generated from Smithy shape ``com.amazonaws.ec2#HostTenancy``."""

from typing import Literal, TypeAlias

HostTenancy: TypeAlias = Literal[
    "default",
    "dedicated",
    "host",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: HostTenancy) -> str:
    return value


def serialize_ec2_query(
    value: HostTenancy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
