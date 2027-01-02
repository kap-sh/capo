"""Generated from Smithy shape ``com.amazonaws.ec2#VpcAttributeName``."""

from typing import Literal, TypeAlias

VpcAttributeName: TypeAlias = Literal[
    "enableDnsSupport",
    "enableDnsHostnames",
    "enableNetworkAddressUsageMetrics",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VpcAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: VpcAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
