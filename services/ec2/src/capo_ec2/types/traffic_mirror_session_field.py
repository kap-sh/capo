"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorSessionField``."""

from typing import Literal, TypeAlias

TrafficMirrorSessionField: TypeAlias = Literal[
    "packet-length",
    "description",
    "virtual-network-id",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: TrafficMirrorSessionField) -> str:
    return value


def serialize_ec2_query(
    value: TrafficMirrorSessionField, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
