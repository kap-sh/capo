"""Generated from Smithy shape ``com.amazonaws.ec2#VpcAttributeName``."""

from typing import Literal, TypeAlias

VpcAttributeName: TypeAlias = Literal[
    "enableDnsSupport",
    "enableDnsHostnames",
    "enableNetworkAddressUsageMetrics",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VpcAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: VpcAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
