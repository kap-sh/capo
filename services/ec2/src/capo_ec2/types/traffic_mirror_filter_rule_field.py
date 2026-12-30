"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorFilterRuleField``."""

from typing import Literal, TypeAlias

TrafficMirrorFilterRuleField: TypeAlias = Literal[
    "destination-port-range",
    "source-port-range",
    "protocol",
    "description",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: TrafficMirrorFilterRuleField) -> str:
    return value


def serialize_ec2_query(
    value: TrafficMirrorFilterRuleField, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
